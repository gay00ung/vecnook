"""Installed-binary folder commands with a local, deterministic embedding server."""
import json
import os
from pathlib import Path
import struct
import subprocess
import unittest
from unittest.mock import patch
import test_search as fixture


class NativeCliTests(unittest.TestCase):
    setUp = fixture.IntegrationTests.setUp
    tearDown = fixture.IntegrationTests.tearDown

    def native(self, *arguments, success=True, timeout=30):
        # A temporary cwd proves the CLI does not load a script from the checkout.
        binary = Path(self.args.binary).resolve()
        result = subprocess.run([binary, *map(str, arguments)], cwd=self.root,
                                capture_output=True, text=True, encoding="utf-8", timeout=timeout)
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stdout

    def test_folder_sync_hybrid_keyword_vector_updates_and_prune(self):
        origin = self.client.url
        args = [self.documents, "--db", self.args.db, "--ollama-url", origin]
        self.assertIn("changed=1", self.native("docs-sync", *args))
        before = len(self.server.inputs)
        self.assertIn("unchanged=1", self.native("docs-sync", *args))
        self.assertEqual(len(self.server.inputs), before)
        for mode in ["hybrid", "keyword", "vector"]:
            result = json.loads(self.native("docs-find", "제목", "--db", self.args.db,
                                "--mode", mode, "--json", "--ollama-url", origin))
            neighbor = result["neighbors"][0]
            self.assertEqual(neighbor["source"], '한글 notes 🚀.md')
            self.assertEqual(neighbor["id"], "0")
            self.assertEqual(neighbor["tags"], [])
            self.assertEqual(result["schema_version"], 1)
            if mode == "hybrid":
                self.assertEqual((neighbor["vector_rank"], neighbor["keyword_rank"]), (1, 1))
        source = self.documents / '한글 notes 🚀.md'
        source.write_bytes(b"ERR-42 updated text\r\nsecond line\n")
        self.assertIn("changed=1", self.native("docs-sync", *args))
        result = json.loads(self.native("docs-find", "ERR-42", "--db", self.args.db,
                                       "--mode", "keyword", "--json", "--ollama-url", origin))
        self.assertEqual(result["neighbors"][0]["text"], source.read_bytes().decode("utf-8"))
        source.unlink()
        self.assertIn("deleted=1", self.native("docs-sync", *args, "--prune"))
        result = json.loads(self.native("docs-find", "ERR-42", "--db", self.args.db,
                                       "--mode", "keyword", "--json", "--ollama-url", origin))
        self.assertEqual(result["neighbors"], [])

    def test_markdown_v1_keeps_literal_markers_inside_the_open_fence(self):
        documents = self.root / "fences"
        documents.mkdir()
        fenced_blocks = {
            "different-marker.md": "~~~~markdown\n```rust\n# Inside the fence\ncode\n```\n~~~~\n",
            "shorter-marker.md": "````markdown\n```\n# Inside the fence\ncode\n```\n`````\n",
            "trailing-content.md": "```markdown\n``` still in the fence\n# Inside the fence\ncode\n```\n",
        }
        outside = "# After the fence\n다음 문단\n"
        for name, body in fenced_blocks.items():
            (documents / name).write_bytes((body + outside).encode("utf-8"))

        self.native("docs-sync", documents, "--db", self.args.db, "--ollama-url",
                    self.client.url, "--chunker", "markdown-v1")
        rows = json.loads(self.native("docs-inspect", "--db", self.args.db))["documents"]
        for name, body in fenced_blocks.items():
            with self.subTest(source=name):
                parts = [row for row in rows if row["source"] == name]
                self.assertEqual([row["text"] for row in parts], [body, outside])
                self.assertEqual([(row["start_line"], row["end_line"]) for row in parts],
                                 [(1, len(body.splitlines())), (len(body.splitlines()) + 1,
                                                               len((body + outside).splitlines()))])

    def test_prune_only_removes_missing_sources_in_scanned_formats(self):
        args = [self.documents, "--db", self.args.db, "--ollama-url", self.client.url, "--json"]
        text = self.documents / "retained.TXT"
        text.write_bytes("텍스트 원문 🚀\r\n".encode("utf-8"))
        markdown = next(self.documents.glob("*.md"))

        def inspect():
            return json.loads(self.native("docs-inspect", self.args.db.parent, self.args.db.name))

        self.native("docs-sync", *args, "--include-text")
        before = inspect()
        self.assertEqual({row["source"] for row in before["documents"]}, {markdown.name, text.name})
        original = next(row for row in before["documents"] if row["source"] == text.name)
        requests = len(self.server.inputs)
        markdown.unlink()

        plan = json.loads(self.native("docs-sync", *args, "--prune", "--dry-run"))
        self.assertEqual(plan["deleted_sources"], [markdown.name])
        self.assertEqual(inspect(), before)
        result = json.loads(self.native("docs-sync", *args, "--prune"))
        self.assertEqual(result["deleted"], 1)
        self.assertEqual(inspect()["documents"], [original])

        text.unlink()
        result = json.loads(self.native("docs-sync", *args, "--prune", "--include-text"))
        self.assertEqual(result["deleted"], 1)
        self.assertEqual(inspect()["documents"], [])
        self.assertEqual(len(self.server.inputs), requests)

    def test_jsonl_roundtrips_maximum_finite_f32_and_rejects_overflow(self):
        source = self.root / "finite"
        restored = self.root / "restored"
        archive = self.root / "finite.jsonl"
        batch = self.root / "finite.tsv"
        identifier = 2**64 - 1
        maximum = float.fromhex("0x1.fffffep+127")
        vector = [maximum, -maximum, -0.0]
        chunk = fixture.search.Chunk("spec.md", 1, 2, "원문 🔎\n두 번째 줄")
        payload = fixture.search.encode_document(identifier, chunk, ["jsonl"])
        batch.write_text(f"put\t{identifier}\t{fixture.search.coordinates(vector)}\t{payload}\n", encoding="utf-8")

        self.native("docs-init", self.root, source.name, 3, "caller-owned-jsonl-test", "l2")
        self.native("docs-batch", "--db", source, batch)
        self.native("docs-export-jsonl", "--db", source, "--output", archive)
        self.native("docs-import-jsonl", archive, "--db", restored)
        [row] = json.loads(self.native("docs-inspect", "--db", restored))["documents"]
        self.assertEqual(row["id"], str(identifier))
        self.assertEqual(row["text"], chunk.text)
        self.assertEqual(row["tags"], ["jsonl"])
        self.assertEqual(struct.pack("<3f", *row["vector"]), struct.pack("<3f", *vector))

        header, row = archive.read_text(encoding="utf-8").splitlines()
        document = json.loads(row)
        overflow = float.fromhex("0x1.ffffffp+127")
        for label, value in (("positive", overflow), ("negative", -overflow)):
            with self.subTest(sign=label):
                document["vector"][0] = value
                invalid = self.root / f"{label}.jsonl"
                invalid.write_text(header + "\n" + json.dumps(document) + "\n", encoding="utf-8")
                target = self.root / f"overflow-{label}"
                self.native("docs-import-jsonl", invalid, "--db", target, success=False)
                self.assertFalse(target.exists())

    def test_jsonl_restores_a_valid_document_over_the_legacy_row_limit(self):
        collection = self.root / "source"
        archive = self.root / "wide-document.jsonl"
        restored = self.root / "restored"
        batch = self.root / "document.tsv"
        identifier = 2**64 - 1
        vector = [-1e15] * 4095 + [-0.0]
        # JSON escaping and decimal attributes expand an otherwise valid payload.
        chunk = fixture.search.Chunk("\x01" * 1021 + ".md", 1, 1, "\x01" * 5997 + "한")
        tags = ["\x01" * 112 + str(i) for i in range(3)]
        maximum = float.fromhex("0x1.fffffffffffffp+1023")
        numbers = {f"value{i}": maximum for i in range(32)}
        payload = fixture.search.encode_document(identifier, chunk, tags, numbers)
        coordinates = fixture.search.coordinates(vector)
        batch.write_text(f"put\t{identifier}\t{coordinates}\t{payload}\n", encoding="utf-8")

        self.native("docs-init", self.root, collection.name, 4096, "caller-owned-row-limit-test", "l2")
        self.native("docs-batch", "--db", collection, batch)
        before = json.loads(self.native("docs-inspect", "--db", collection))["documents"]
        self.native("docs-export-jsonl", "--db", collection, "--output", archive)
        header, row = archive.read_bytes().splitlines(keepends=True)
        row_limit = 192 * 1024
        self.assertGreater(len(row), 128 * 1024)
        self.assertLess(len(row), row_limit)
        self.native("docs-import-jsonl", archive, "--db", restored)
        after = json.loads(self.native("docs-inspect", "--db", restored))["documents"]
        self.assertEqual(after, before)
        self.assertEqual(struct.pack("<4096f", *after[0]["vector"]), struct.pack("<4096f", *vector))

        padded = self.root / "row-at-limit.jsonl"
        exact = row[:-1].ljust(row_limit - 2) + b"\r\n"
        self.assertEqual(len(exact), row_limit)
        padded.write_bytes(header + exact)
        exact_db = self.root / "restored-at-limit"
        self.native("docs-import-jsonl", padded, "--db", exact_db)
        self.assertEqual(json.loads(self.native("docs-inspect", "--db", exact_db))["documents"], before)

        oversized = self.root / "row-over-limit.jsonl"
        oversized.write_bytes(header + exact[:-2] + b" \r\n")
        refused = self.root / "restore-over-limit"
        self.native("docs-import-jsonl", oversized, "--db", refused, success=False)
        self.assertFalse(refused.exists())
        self.assertEqual(json.loads(self.native("docs-inspect", "--db", collection))["documents"], before)

    def test_jsonl_export_matches_restore_document_limit(self):
        collection = self.root / "source"
        archive = self.root / "restorable.jsonl"
        restored = self.root / "restored"
        batch = self.root / "documents.tsv"
        chunk = fixture.search.Chunk("source.md", 1, 1, "원문")
        limit = 10_000
        self.native("docs-init", self.root, collection.name, 1, "caller-owned-limit-test", "l2")

        def insert(first, stop):
            with batch.open("w", encoding="utf-8") as stream:
                for identifier in range(first, stop):
                    payload = fixture.search.encode_document(identifier, chunk, [])
                    stream.write(f"put\t{identifier}\t{identifier+1}\t{payload}\n")
            self.native("docs-batch", "--db", collection, batch)

        def documents(db):
            return json.loads(self.native("docs-inspect", "--db", db))["documents"]

        for first in range(0, limit, 1024):
            insert(first, min(first + 1024, limit))
        self.assertIn("Exported 10000 documents",
                      self.native("docs-export-jsonl", "--db", collection, "--output", archive))
        # Large restores stage batches with durable writes, which can be slower on CI.
        self.native("docs-import-jsonl", archive, "--db", restored, timeout=120)
        original = documents(collection)
        self.assertEqual(len(original), limit)
        self.assertEqual(documents(restored), original)

        insert(limit, limit + 1)
        before = documents(collection)
        self.assertEqual(len(before), limit + 1)
        rejected = self.root / "over-limit.jsonl"
        self.native("docs-export-jsonl", "--db", collection, "--output", rejected, success=False)
        self.assertFalse(rejected.exists())
        self.assertEqual(documents(collection), before)

    def test_default_find_selects_identifiers_and_keyword_queries_do_not_request_embeddings(self):
        origin = self.client.url
        self.native("docs-sync", self.documents, "--db", self.args.db, "--ollama-url", origin)
        default = json.loads(self.native("docs-find", "ERR_IO_27", "--db", self.args.db,
                                         "--json", "--ollama-url", origin))
        self.assertEqual(default["mode"], "hybrid")
        self.assertEqual(default["retrieval_mode"], "hybrid")
        prose = json.loads(self.native("docs-find", "How do I recover documents?", "--db", self.args.db,
                                       "--json", "--ollama-url", origin))
        self.assertEqual(prose["retrieval_mode"], "vector")
        before = len(self.server.inputs)
        fixture.Handler.broken = True
        fixture.Handler.digest = "changed-model"
        self.native("docs-find", "제목", "--db", self.args.db,
                    "--mode", "keyword", "--ollama-url", origin)
        self.assertEqual(len(self.server.inputs), before)
        self.native("docs-find", "제목", "--db", self.args.db,
                    "--ollama-url", origin, success=False)

    def test_help_and_missing_python_have_actionable_messages(self):
        self.assertIn("--prune", self.native("docs-sync", "--help"))
        self.assertIn("--mode", self.native("docs-find", "--help"))
        binary = Path(self.args.binary).resolve()
        result = subprocess.run([binary, "docs-sync", self.documents, "--db", self.args.db],
                                env=dict(os.environ, VECNOOK_PYTHON=str(self.root / "absent-python")),
                                capture_output=True, text=True, timeout=30)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Python 3.10+", result.stderr)
        self.assertFalse(self.args.db.exists())

    def test_unicode_output_survives_a_non_utf8_parent_environment(self):
        origin = self.client.url
        with patch.dict(os.environ, {"PYTHONIOENCODING": "ascii"}):
            self.native("docs-sync", self.documents, "--db", self.args.db, "--ollama-url", origin)
            result = json.loads(self.native("docs-find", "제목", "--db", self.args.db,
                                           "--mode", "keyword", "--json", "--ollama-url", origin))
        self.assertEqual(result["neighbors"][0]["source"], '한글 notes 🚀.md')
