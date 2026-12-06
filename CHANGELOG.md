# Changelog

## 1.11.5

- Batch physically contiguous original records in ascending ID order for exact
  searches with the default snapshot file reader. If a grouped read fails, the
  reader checks the first record individually to preserve error order.
  [#41](https://github.com/gay00ung/vecnook/pull/41)
- Pair core and Python wheel 1.11.5 with optional companion 0.1.14. The companion
  pins the exact core version and maps complete segments.
- The [checked 1.11.5 RC1](https://github.com/gay00ung/vecnook/releases/tag/v1.11.5-rc.1) records three source and four actual registry workloads,
  71 document tests, both remote tag installs, eight native archives and
  independent verification of all public release assets.

<details>
<summary>Prerelease history</summary>

## 1.11.5-rc.1

- Batch reads of physically contiguous records during exact snapshot searches
  with the default file reader. Reuse the read buffer while retaining the
  original ID order, f32 vectors, distance arithmetic and metadata.
- Preserve individual positional reads for replacement segment readers,
  including companion full-segment mmap. Cover batch boundaries, filter
  ordering and partial read errors with regression tests.
- Candidate versions are core 1.11.5-rc.1, Python wheel 1.11.5rc1 and optional
  companion 0.1.14-rc.1. Follow [1.11.5 candidate QA](https://github.com/gay00ung/vecnook/blob/main/docs/qa-1.11.5.md).

</details>

## 1.11.4

- Restore valid wide JSONL rows exported by prior releases. The CLI checks the
  same 192 KiB UTF-8 row bound during export and import. [#37](https://github.com/gay00ung/vecnook/pull/37)
- Run Windows distribution validation in a verified NTFS directory on both
  Windows runners. [#38](https://github.com/gay00ung/vecnook/pull/38)
- Pair core and Python wheel 1.11.4 with optional companion 0.1.13. The companion
  pins the exact core version and maps complete segments.
- The [checked 1.11.4 RC2](https://github.com/gay00ung/vecnook/releases/tag/v1.11.4-rc.2) records three source and four actual registry workloads,
  71 document tests, both remote tag installs, eight native archives and
  independent verification of all public release assets.

<details>
<summary>Prerelease history</summary>

## 1.11.4-rc.2

- Restore valid JSONL documents with a per-row limit of 192 KiB. Both CLI
  commands check that same UTF-8 limit before claiming a destination. Earlier
  exports with a wide valid row now restore their original fields and f32 bits.
- Run Windows distribution checks in a verified NTFS directory even when
  the hosted runner's checkout is on ReFS.
- Candidate versions are core 1.11.4-rc.2, Python wheel 1.11.4rc2 and optional
  companion 0.1.13-rc.2. [1.11.4 candidate QA](https://github.com/gay00ung/vecnook/blob/main/docs/qa-1.11.4.md)

</details>

## 1.11.3

- Keep short fenced code blocks together when using the optional `markdown-v1`
  chunker. The CLI preserves headings inside fences containing a shorter or
  different marker, or a marker followed by text. Sync affected files to update
  their chunks. [#35](https://github.com/gay00ung/vecnook/pull/35)
- Pair core and Python wheel 1.11.3 with optional companion 0.1.12. The companion
  pins the exact core version and maps complete segments.
- The [checked RC1](https://github.com/gay00ung/vecnook/releases/tag/v1.11.3-rc.1) records three source workloads,
  four independent registry workloads, 70 document tests, Python wheel and
  remote tag installations, eight native archives and the public asset checks.

<details>
<summary>Prerelease history</summary>

## 1.11.3-rc.1

- Keep small fenced Markdown blocks together in the optional `markdown-v1`
  chunker. A closing fence uses the opening marker and is at least as long.
  Literal shorter markers and markers with trailing content remain in the
  block. The installed CLI regression checks the original text and line ranges.
- Pair core `1.11.3-rc.1`, Python wheel `1.11.3rc1` and optional companion
  `0.1.12-rc.1`. [1.11.3 candidate QA](https://github.com/gay00ung/vecnook/blob/main/docs/qa-1.11.3.md)

</details>

## 1.11.2

- Check the JSONL importer’s 512 MiB limit using exact UTF-8 bytes before
  creating an export. The installed-CLI regression checks rejection before
  any output and confirms the source can still be restored. Use native
  binary export and import for larger archives. [#33](https://github.com/gay00ung/vecnook/pull/33)
- Pair core and Python wheel 1.11.2 with optional companion 0.1.11. The companion
  pins the exact core version and maps complete segments.
- The [checked RC1](https://github.com/gay00ung/vecnook/releases/tag/v1.11.2-rc.1) records three source workloads,
  four independent registry workloads, 69 document tests, Python wheel and
  remote tag installations, eight native archives and the public asset checks.

<details>
<summary>Prerelease history</summary>

## 1.11.2-rc.1

- Check the JSONL importer's 512 MiB file limit before creating an export.
  Count UTF-8 bytes including the header and line endings. Use native binary
  transfer for larger archives.
- Pair core `1.11.2-rc.1`, Python wheel `1.11.2rc1` and optional companion
  `0.1.11-rc.1`. [1.11.2 candidate QA](https://github.com/gay00ung/vecnook/blob/main/docs/qa-1.11.2.md)

</details>

## 1.11.1

- Check the JSONL importer’s 10,000-document limit before creating an export.
  The CLI round-trip regression restores 10,000 original records and confirms
  that exporting 10,001 fails before creating a file. Use native binary export
  and import for larger collections. [#31](https://github.com/gay00ung/vecnook/pull/31)
- Pair core and Python wheel 1.11.1 with optional companion 0.1.10. The companion
  pins the exact core version and maps complete segments.
- Candidate verification covered three source workloads, four registry
  workloads, 68 document tests, Python wheel and remote tag installations,
  eight native archives and independent public asset downloads.
  [Checked 1.11.1 RC1](https://github.com/gay00ung/vecnook/releases/tag/v1.11.1-rc.1)

<details>
<summary>Prerelease history</summary>

## 1.11.1-rc.1

- Refuse JSONL exports above 10,000 documents before creating an output file.
  The installed CLI regression restores exactly 10,000 original records and
  checks that the next document causes a clean refusal. Use the native binary
  export and import commands for larger collections.
- Pair core `1.11.1-rc.1`, Python wheel `1.11.1rc1` and optional companion
  `0.1.10-rc.1`. [1.11.1 candidate QA](https://github.com/gay00ung/vecnook/blob/main/docs/qa-1.11.1.md)

</details>

## 1.11.0

- Add an optional standard-library read-only SQLite SELECT/JOIN example that
  emits existing JSONL v1 from app-owned vectors and model identity. Nine column
  aliases define document mapping with bounded SQL, row and output handling.
  Refuse writes/ATTACH/PRAGMA/extensions and validate before exclusive output
  creation. Preserve original UTF-8/line endings, full-u64 IDs, typed attributes,
  maximum finite f32 and signed-zero bits through installed-CLI import/export.
  The new example needs Python 3.11+ and SQLite 3.22+; the existing Python client
  and document CLI retain Python 3.10 support.
  [#29](https://github.com/gay00ung/vecnook/pull/29)
- Pair core and Python wheel 1.11.0 with optional companion 0.1.9, requiring
  exactly core 1.11.0 and retaining full-segment mmap. Core stays dependency-free,
  with Rust 1.89, original records, default search and 1.x storage contracts.
- The [checked RC2](https://github.com/gay00ung/vecnook/releases/tag/v1.11.0-rc.2)
  records three full source workloads, four independent full registry workloads,
  eight actual registry consumers per crate, 67 document tests including eight SQLite tests
  and nine HTML tests, installed-wheel checks, both remote tag installs, eight native
  archives and all independently verified public release assets.

<details>
<summary>Prerelease history</summary>

## 1.11.0-rc.2

- Resolve a relative integration-test CLI path before running it from a temporary
  directory, matching POSIX CI and existing document fixtures. RC1 source CI failed
  at this test-launch boundary; changed test sources require fresh RC2 validation.

- Add an optional read-only SQLite-to-JSONL v1 example with application-owned
  SELECT mapping, vectors and model identity. Join existing app data without
  adding a SQL engine or a new core data model. Check input/output/query limits,
  duplicate IDs and current document contracts before creating a new output.
- Preserve UTF-8/line endings, full-u64 IDs, typed attributes, finite f32 extrema
  and signed-zero values through installed-CLI import/export. Verify a retained
  WAL read snapshot, refused writes/ATTACH/PRAGMA/extensions, bounded query work
  and no output on validation failure. This new example requires Python 3.11+
  and SQLite 3.22+; existing Python client/CLI support remains Python 3.10+.
- Pair core `1.11.0-rc.2`, Python `1.11.0rc2` and optional companion
  `0.1.9-rc.2`, requiring that exact core. Core remains dependency-free with
  Rust 1.89, original records, default search and 1.x storage; the companion
  retains full-segment mmap. Fresh source and registry validation is pending.
  [Candidate QA](https://github.com/gay00ung/vecnook/blob/feature/v1.11.0-sqlite-jsonl/docs/qa-1.11.md)

</details>

## 1.10.0

- Add an optional standard-library static HTML-to-JSONL v1 example with
  application-provided embeddings. Extract ordered text with bounded input and
  explicit whitespace/entity/exclusion/whole-source-line semantics. Validate
  import/export/re-import through the installed CLI, preserving text, tags, model
  identity, full-u64 IDs, maximum finite f32 values and signed-zero bits.
  [#27](https://github.com/gay00ung/vecnook/pull/27)
- Pair core and Python wheel 1.10.0 with optional companion 0.1.8, which requires
  exactly core 1.10.0 and retains full-segment mmap. Rust 1.89, CLI JSON v1,
  original records, default search and 1.x storage contracts remain supported.
- The [checked RC1](https://github.com/gay00ung/vecnook/releases/tag/v1.10.0-rc.1)
  records four independent 24-hour registry workloads, eight exact registry
  consumers per crate, HTML and installed-wheel regressions, remote annotated-tag
  installs and verified native/public assets. The application owns embeddings
  and model identity; no model selection/download or external document upload is
  added.

<details>
<summary>Prerelease history</summary>

## 1.10.0-rc.1

- Add an optional standard-library static HTML-to-JSONL v1 example with
  application-provided embeddings. Specify text/whitespace/entity/exclusion and
  whole-source line semantics, enforce bounded input and existing document limits,
  and verify installed-CLI import/export/re-import without a model server.
- Pair core `1.10.0-rc.1`, Python wheel `1.10.0rc1` and companion `0.1.8-rc.1`.
  Fresh candidate source and registry validation is pending.
  [Candidate QA](https://github.com/gay00ung/vecnook/blob/feature/v1.10.0-html-jsonl/docs/qa-1.10.md)

</details>

## 1.9.1

- Restore JSONL exports produced by the CLI at the largest finite positive and
  negative f32 values, including exports from 1.9.0. Preserve their exact bits,
  signed zero, original UTF-8 and full-u64 IDs. Reject overflow before destination
  creation. [#25](https://github.com/gay00ung/vecnook/pull/25)
- Pair core and Python wheel 1.9.1 with optional companion 0.1.7, which requires
  exactly core 1.9.1 and retains full-segment mmap.
- The [checked RC1](https://github.com/gay00ung/vecnook/releases/tag/v1.9.1-rc.1)
  records four independent 24-hour registry workloads, exact installed consumers,
  native archives and the wheel's restore regression.

<details>
<summary>Prerelease history</summary>

## 1.9.1-rc.1

- Restore JSONL exports that contain the largest finite `f32` values.
  Import preserves their original bits and rejects overflow before creating a
  destination collection.
- Pair core `1.9.1-rc.1`, Python wheel `1.9.1rc1` and companion `0.1.7-rc.1`.
  [Candidate QA](https://github.com/gay00ung/vecnook/blob/main/docs/qa-1.9.1.md)

</details>

## 1.9.0

- Python `Client.sync(include_text=True)` scans UTF-8 `.txt` files alongside
  Markdown. Preview, write and prune use the selected formats. Markdown-only
  calls keep previously indexed text files. [#23](https://github.com/gay00ung/vecnook/pull/23)
- Pair core `1.9.0`, Python wheel `1.9.0` and optional companion `0.1.6`.
  The companion requires exactly core `1.9.0` and maps complete segments.
- The [checked RC1](https://github.com/gay00ung/vecnook/releases/tag/v1.9.0-rc.1) includes four independent 24-hour registry
  workloads, the Python wheel regression and both packages' verified registry
  installations. [Versioned QA record](https://github.com/gay00ung/vecnook/blob/e1e703c8f935f9dc22bec6922bf8e35762136c0c/docs/qa-1.9.md)

<details>
<summary>Prerelease history</summary>

## 1.9.0-rc.1

- Python `Client.sync` accepts `include_text=True` for the existing opt-in
  UTF-8 text scan. Dry-run and prune follow the CLI's selected formats.
  Markdown remains the default.
- Pair core `1.9.0-rc.1`, Python wheel `1.9.0rc1` and optional companion
  `0.1.6-rc.1`. [Candidate QA](https://github.com/gay00ung/vecnook/blob/main/docs/qa-1.9.md)

</details>

## 1.8.1

- Keep previously indexed `.txt` records when `docs-sync --prune` scans
  Markdown only. Pass `--include-text` to prune missing text files as well.
  Dry-run and write use the same scope.
  [#21](https://github.com/gay00ung/vecnook/pull/21)
- Pair core `1.8.1`, Python wheel `1.8.1` and optional companion `0.1.5`.
  The companion requires exactly core `1.8.1` and maps complete segments.
  Rust 1.89, original text and f32 vectors, the Rust API, CLI JSON v1,
  default searches and 1.x storage formats remain supported.
- The [checked RC1](https://github.com/gay00ung/vecnook/releases/tag/v1.8.1-rc.1) records the four independent 24-hour
  workloads and the verified registry installations.
  [Versioned QA record](https://github.com/gay00ung/vecnook/blob/6165904d73b1d5925385db1bc459cef01ff7a1c9/docs/qa-1.8.1.md)

<details>
<summary>Prerelease history</summary>

## 1.8.1-rc.1

- Keep previously indexed `.txt` records when `docs-sync --prune` scans
  Markdown only. Pass `--include-text` to prune missing text files as well.
  `--dry-run` and the write use the same scope. The Rust API, CLI JSON v1,
  storage format and search defaults are unchanged.
- Pair core `1.8.1-rc.1`, Python wheel `1.8.1rc1` and companion
  `0.1.5-rc.1`. [Candidate QA](https://github.com/gay00ung/vecnook/blob/main/docs/qa-1.8.1.md).

</details>

## 1.8.0

- Run the packaged [Node.js local snapshot app](docs/engine-generations.md#nodejs-snapshot-session-example)
  with Node.js 24. The app publishes a two-record fixture and streams searches
  filtered to one ID. After an update, the pinned reader still returns the
  original note; a reopened session returns the revision.
  [#18](https://github.com/gay00ung/vecnook/pull/18)
- Pair the Python 1.8.0 wheel with the core 1.8.0 CLI. The optional
  vecnook-accel 0.1.4 companion requires exactly core 1.8.0 and maps complete
  segments. Rust 1.89, original records and f32 vectors, CLI JSON v1,
  default searches and 1.x storage formats remain supported.
- The packaged docs link to the [versioned QA record](https://github.com/gay00ung/vecnook/blob/v1.8.0/docs/qa-1.8.md), which stays in the
  repository. The [public RC1](https://github.com/gay00ung/vecnook/releases/tag/v1.8.0-rc.1) records four independent 24-hour registry
  checks, the installed consumers and their verified assets.
  [#19](https://github.com/gay00ung/vecnook/pull/19)

<details>
<summary>Prerelease history</summary>

## 1.8.0-rc.1

- Run a complete [Node.js snapshot app](docs/engine-generations.md#nodejs-snapshot-session-example)
  that publishes a fixture, streams ID-filtered searches and reopens a reader
  after publishing an update. The example shows the original record through
  the pinned reader and the revision through the new session.
  [#18](https://github.com/gay00ung/vecnook/pull/18)
- Prepare core `1.8.0-rc.1`, Python `1.8.0rc1` and exact-core companion
  `0.1.4-rc.1`. [1.8 candidate QA](https://github.com/gay00ung/vecnook/blob/f88d3f72ba1819e7e7e7d6026c033cd8dd70d6e6/docs/qa-1.8.md)

</details>

## 1.7.0

- Open a published generation from Node.js and reuse one local snapshot reader
  across repeated vector searches. `searchBatch` pulls one vector per result
  and preserves request order. Close the session to release its generation pin
  and any prepared-cache lease. [Node.js usage](docs/engine-generations.md#nodejs-snapshot-session-example) · [#15](https://github.com/gay00ung/vecnook/pull/15)
- The Node.js bridge preserves full u64 IDs as decimal strings, UTF-8 metadata
  and signed-zero distances. ID filters accept decimal strings or `BigInt`, and vectors accept arrays
  or `Float32Array` vectors. A native query error leaves the pinned session
  available for the next request. [#15](https://github.com/gay00ung/vecnook/pull/15)
- Pair the Python 1.7.0 wheel with the core 1.7.0 CLI. Optional
  `vecnook-accel 0.1.3` pins exactly core `1.7.0` and uses full-segment mmap.
  Rust 1.89, original records and `f32` vectors, CLI JSON v1, default searches
  and the 1.x storage formats remain supported. [1.7 candidate QA](https://github.com/gay00ung/vecnook/blob/v1.7.0/docs/qa-1.7.md)

<details>
<summary>Prerelease history</summary>

## 1.7.0-rc.1 — candidate preparation

- Add a [Node.js snapshot session example](docs/engine-generations.md#nodejs-snapshot-session-example)
  for repeated searches and streaming batches against one published generation.
  The bridge preserves full u64 IDs, UTF-8 metadata and signed zero, and closes
  the local reader to release its generation and cache leases.
  [#15](https://github.com/gay00ung/vecnook/pull/15)
- Prepare the Python 1.7.0rc1 wheel and pair `vecnook-accel 0.1.3-rc.1` with
  exactly core `1.7.0-rc.1`. The [1.7 candidate QA](https://github.com/gay00ung/vecnook/blob/v1.7.0/docs/qa-1.7.md) tracks the
  new source and registry checks.

</details>

## 1.6.0

- Add Python `SnapshotSession` for applications that search the same published
  generation repeatedly. It retains one native reader and streams a batch one
  query at a time. Mutable `Client` calls still open their collection per request.
  [#13](https://github.com/gay00ung/vecnook/pull/13)
- Choose resident SQ8 or an explicitly prepared cache when opening the session.
  Startup diagnostics report store open and cache work separately. Calls on one
  session are serialized with bounded startup and request I/O. Native query
  errors can be recovered on the same snapshot. Closing the session or leaving
  its context manager releases the reader and any cache lease.
  [#13](https://github.com/gay00ung/vecnook/pull/13)
- Preserve full-range IDs, original UTF-8 and the sign of zero in native
  inner-product distances returned through Python.
  [#13](https://github.com/gay00ung/vecnook/pull/13)
- Pair optional `vecnook-accel 0.1.2` with exactly core `1.6.0`. Use the
  Python 1.6.0 wheel with the core CLI. Rust 1.89, JSON v1 and the 1.x storage
  formats remain supported. See the [1.6 candidate record](https://github.com/gay00ung/vecnook/blob/v1.7.0/docs/qa-1.6.md)
  for the verified packages, platforms and workloads.

<details>
<summary>Prerelease history</summary>

## 1.6.0-rc.2 — candidate preparation

- Preserve the sign of inner-product distance JSON `-0` in the new Python session
  decoder; verify its f64 bits against an actual native search. Keep the local,
  unpublished RC1 source archive as superseded preparation evidence. No RC1
  full-duration run or registry publication started.

## 1.6.0-rc.1 — local preparation history

- Add the standard-library Python `SnapshotSession` over the existing native
  JSONL protocol, with one pinned generation/child, streaming batch results,
  explicit prepared-cache options and separate initial timing diagnostics.
- Serialize shared-instance calls and bound startup/request pipe I/O, including
  blocked writes. Close/reap on protocol failure or timeout, retain native query
  error categories without silently reopening, and release pins/cache leases
  through a context manager or idempotent close.
- Exercise actual subprocess failures and published 1.5 CLI compatibility,
  full-u64 IDs, original UTF-8/signed zero, old-generation retention, cache lease
  refusal/release and idle expiry. Existing mutable `Client` calls and the Rust
  engine, native protocol, dependency-free safe core and Rust 1.89 stay unchanged.
- Prepare core 1.6.0-rc.1, Python 1.6.0rc1 and exact-core companion 0.1.2-rc.1.
  New archive identities require fresh source/registry/full-duration gates;
  candidate publication and stable 1.6.0 approval remain pending.

</details>

## 1.5.0 — 2026-10-31

- Promote RC2's bounded JSONL snapshot sessions/batches, prepared SQ8 caches/leases and accepted HNSW scoring change, paired with exact-core companion 0.1.1 and Python 1.5.0. Preserve the checked runtime, tests, packaged tools, build settings, dependency-free safe core, Rust 1.89, original f32 records and existing default-search/storage contracts. P2 bounded-window mmap stays excluded.
- Complete the exact registered RC2's separate core, session/cache and mapped-reader workloads: 86400.568117542 seconds/189106 ACKs; 86400.22028595908 seconds/1449203 requests/354 sessions/all leases released/zero re-encodings; and 86400.024580708 seconds/140577169 checked records/332 generations. The reader binds the final successful publisher receipt.
- Verify eight core and eight paired companion registry consumers on Linux/macOS/Windows Server x64 NTFS/actual Windows 11 ARM64 NTFS with MSRV and stable, remote tag installations, tag CI/eight native ZIPs, the official paired gate and every one of RC2's 75 public assets. Keep source-only/registry/earlier-candidate identities separate in [candidate QA](https://github.com/gay00ung/vecnook/blob/v1.7.0/docs/qa-1.5.md).
- Retain original development measurement revisions, binaries, compiler, API scopes, startup/validation/preparation costs and all latency/RSS samples. Independent external-user and production-app observations remain unmeasured.

## 1.5.0-rc.2 — candidate preparation

- Include the accepted HNSW four-candidate distance-scoring improvement while preserving f64 coordinate order, distance bits, graph candidate order and search settings. Keep the original path below 32 dimensions.
- Preserve the [32-process before/after measurements](docs/engine-comparison.md) and 12,264-search equivalence checks under their actual development-binary identities, including shared-host variation and all outliers.
- Freeze the changed runtime and additional packaged benchmark/comparison/demo tools in a fresh candidate. Prepare core 1.5.0-rc.2, exact-core companion 0.1.1-rc.2 and Python 1.5.0rc2; preserve RC1 archives, receipts and healthy workloads without reusing their approval for RC2.
- Require fresh source checks and exact-registry core/mapped/session full-duration gates before stable promotion. Mark SciFact group-memory samples without live engine PIDs as unavailable, preserving original samples and separate native high-water measurements. P2 bounded-window mmap remains excluded.

## 1.5.0-rc.1 — 2026-10-29 (prerelease)

- Add bounded JSONL generation sessions and batches with one pinned view, explicit close, EOF/idle cleanup and recoverable request errors.
- Add explicitly prepared, checksummed SQ8 caches with source identity, atomic completion, directory quotas and reader leases. Scan codes through a default 1 MiB workspace, preserving original reranking and resident SQ8 results.
- Use exact bounded i32 accumulation in the new cached-code scan, with full i8-range and maximum-dimension equality tests. Keep the dependency-free safe core, existing formats and default searches.
- Record actual CLI, peak RSS, simultaneous-reader and failure-boundary checks in [development validation](docs/validation-1.5.md). Keep the bounded mmap experiment outside the public companion.
- Prepare the 0.1.1-rc.1 companion against exact core 1.5.0-rc.1 and the Python 1.5.0rc1 client metadata. Extend the mixed soak with prepared-cache/lease checks and add an independent full-duration session/cache workload.

## 1.4.0 — 2026-10-27

- Promote the checked segmented-generation, SQ8 and process-reader APIs, paired with optional `vecnook-accel 0.1.0` SIMD/mmap. Preserve the candidate's runtime, tests, tools, build settings, Rust 1.89 support, original f32 data and existing mutable-store/default-search contracts.
- Complete the exact core RC's 86,401.129295292-second workload with 189,174 acknowledged mutations, 89 restarts, 17 backups, 710 publications, 355 SQ8 checks and 17 generation backups. Its independent mapped reader completed 86,400.107458791 seconds, 138,567,541 checked records and 248 observed generations, bound to the final publisher receipt.
- Verify eight core and eight paired companion registry consumers on Linux, macOS, Windows Server NTFS and Windows 11 ARM64 NTFS with MSRV and stable. Update exact-version installation instructions and [validation evidence](docs/validation-1.4.md), retaining all latency/RSS samples and CLI open/build costs. External first-use observations remain unmeasured.

## 1.4.0-rc.1 — 2026-10-26

- Add a separate segmented immutable store with streamed original-f32 publication, checksummed manifests/CURRENT, process-reader pins, explicit generation refresh and safe garbage collection. Database/Collection can publish acknowledged views; existing formats, exclusive legacy ownership and default search remain compatible.
- Add reusable symmetric SQ8 candidate scans with bounded pools, original-vector exact reranking, ID eligibility, original backup and `snapshot-*` CLI commands. Keep originals and distinguish result-count completeness from ANN recall.
- Add the optional `vecnook-accel 0.1.0-rc.1` companion: runtime AVX2/NEON with scalar-equivalent ordered f64 arithmetic, explicit immutable-file mmap safety boundary, native demo/search CLI and process-reader tests. Unsafe code stays outside the dependency-free core.
- Add actual publisher interruption/I/O/corruption coverage, paired original-oracle/recall/latency/full-RSS/capacity measurements, dual-package registry consumers and fresh generation/SQ8/mapped-reader soak gates. [1.4 validation](docs/validation-1.4.md) records measurements and the subsequent registered-candidate QA; 1.3 receipts do not approve this candidate.

## 1.3.0 — 2026-10-21

- Promote RC2's document previews, embedding reuse, explanations, optional Korean matching, bounded context/grouping, JSONL exchange and application-worker operations. Include its English BM25 ranking correction and reduced keyword-index construction allocations.
- Complete the exact registered RC2's 86,400.650580-second mixed workload with 189,268 acknowledged mutations, 89 restarts and 17 independent backup verifications. Eight CI registry consumers and a local Mac consumer passed, including Windows 11 ARM64/NTFS with Rust 1.89 and stable.
- Preserve the candidate's normalized runtime, tests, tools and build settings. Update exact 1.3.0 installation instructions and [validation results](docs/validation-1.3.md), including all RSS samples and the additional sustained search measurements. External first-use observations remain unmeasured.

## 1.3.0-rc.2 — 2026-10-20

- Fix the optional Korean analyzer's BM25 length normalization: added grams no longer inflate original document lengths. Queries without Hangul syllables retain the default word scores and order in mixed-language collections.
- Reduce keyword-index construction allocations and spare posting-tree capacity on reopen and analyzer changes. Invariant checks rebuild the selected analyzer once. Original text, f32 vectors, default results and persisted formats remain compatible; see [the measured comparison](docs/validation-1.3.md).
- Supersede RC1 and require new registry consumers and a fresh candidate-bound 24-hour workload before stable promotion.

## 1.3.0-rc.1 — 2026-10-20

- Added read-only document/vector inspection and sync dry-run plans without recovering or modifying database files. Unchanged embedding inputs reuse original stored vectors, including metadata-only edits.
- Added environment checks, document path aliases, per-command help, structured error opt-in, explicit empty-result messages and search explanations.
- Added opt-in Korean word grams, structural Markdown chunking, UTF-8 text input, source grouping, bounded adjacent context and distance bounds. Default tokenization and retrieval selection remain unchanged; context retains filters.
- Added queued keyword/hybrid queries, live queue activity, owning-handle diagnostics, compaction, policy maintenance and named backups.
- Added bounded JSONL exchange, new-path model reindex with source verification, a standard-library Python subprocess client and an asynchronous Node.js example.
- Added native CLI archive/checksum CI and expanded correctness/relevance checks. Candidate distribution and 24-hour stable-release gates must complete before stable promotion.


## 1.2.0 — 2026-10-16

- Promote the checked `1.2.0-rc.1` memory/update improvements and compound document filters to stable, retaining the standard-library-only Rust core and Rust 1.89 support.
- Complete the registered archive's 86,401.130573-second mixed workload with 189,283 acknowledged mutations, 89 restarts and 17 independent backup verifications. Eight exact-registry consumers pass on Linux, macOS, Windows Server and Windows 11 ARM64/NTFS with Rust 1.89 and current stable.
- Preserve the candidate's normalized runtime, tests, tools and build settings. Provide exact stable installation instructions, [measured results](docs/validation-1.2.md) and [reader migration guidance](docs/compatibility.md#migrating-from-11-to-12).

## 1.2.0-rc.1 — 2026-10-15

- Add indexed AND/OR/NOT expressions, finite numeric intervals and Gregorian date intervals to vector, keyword and hybrid document search. Preserve source/all-tag conditions and add the owned-filter app-worker method.
- Add bounded Number/Date metadata and opt-in VDOC2 payloads. Default documents keep byte-identical VDOC1; 1.2 reads existing files, including actual 1.1 snapshots/WAL/cache. Attribute-bearing documents require a 1.2 document reader.
- Add `--where` to document search commands and `--record-metadata` for Markdown file byte counts and UTC modification dates, with inferred repeat sync and explicit opt-out.
- Stream snapshots/caches, move live payloads during durable compaction, release inactive payload strings, pack search scratch bits, update repeated-ID batch postings once and clone only returned RRF documents.
- Compare fresh-process memory/update/search measurements with registry 1.1.0; add independent compound-filter oracles, streaming fault coverage and candidate-bound distribution/long-soak checks. [Measurements and validation status](docs/validation-1.2.md) distinguish local checks from the required full-duration registry QA.

## 1.1.0 — 2026-10-15

- Promote the checked `1.1.0-rc.1` document-search implementation to stable. Runtime source, tests, tools and build settings match the registered candidate after normalizing the package version; the existing 1.x API, JSON v1 and storage/model contracts remain compatible.
- Complete the registered archive's 86,401-second mixed workload with 189,284 acknowledged mutations, 89 restarts and 17 independent backup verifications. Exact-registry consumers pass on Linux, macOS, Windows Server and Windows 11 ARM64/NTFS with Rust 1.89 and current stable.
- Provide exact stable-version installation instructions and the measured search/first-use results in [1.1 validation](docs/validation-1.1.md). BM25/RRF, selective-filter Auto search and installed folder commands are described below.

## 1.1.0-rc.1 — 2026-10-14

- Add standard-library BM25 document postings and RRF hybrid search with indexed source/tag filters, branch ranks/scores and deterministic ties. Rebuild postings from existing original payloads after restart, backup and import; preserve API/JSON v1 and storage compatibility.
- Select exact vector search automatically for filtered sets of at most 4096 candidates and at most 1/8 of active records. Report `SelectiveFilter`; allow callers to disable the new threshold and preserve forced HNSW.
- Include the Python standard-library Markdown client in the CLI. `docs-sync` imports/updates a folder and `docs-find` infers model settings. Automatic text selection uses hybrid for explicit identifiers and vector ranking for prose; all modes remain selectable.
- Compare vector/BM25/RRF/automatic selection with fixed English/Korean questions and an error-code catalog. Extend the mixed workload to check lexical/fused ranks, selective Auto, document deletion, restart, independent backups and logical restore.

## 1.0.0 — 2026-10-09

- Preserve the public API, JSON v1 and storage/model contracts from `1.0.0-rc.1`; runtime source, tests and build settings remain identical after normalizing the package version.
- Provide exact stable-version installation instructions. Publication requires the completed candidate-bound distribution, Windows 11 NTFS and 24-hour/100k-mutation evidence described in [candidate validation](docs/release-readiness.md).

## 1.0.0-rc.1 — 2026-10-07

This candidate freezes the public API, CLI JSON v1 and storage/model compatibility contracts. Stable 1.0 publication additionally requires candidate-bound registry checks on all six OS/toolchain pairs, a completed 24-hour/100k acknowledged-mutation workload and Windows 11 NTFS installation/restore evidence. External adoption remains unmeasured.

- Complete document-folder sync/query/backup/restore and Rust application write/query/checkpoint/restart workflows; verify fresh packaged consumers and exact registry CLI/library resolution.
- Measure 13 operating-range cases with repeated independent processes, filtered/churn workloads and a pinned USearch Rust comparison. Expose p99 timings and constant-time capacity reports; avoid ID-subset preparation when collection filters cover every active document.
- Add feature and usage feedback forms, an engine-selection guide and an evidence-based release procedure.

- Validate storage failure points, seeded parser mutations and actual 0.1/0.2/0.3 upgrade files; add a mixed-workload runner with independently replayed ACK logs.

- Add read-only diagnostics, snapshot/node headroom, bounded logical export/import and collection backup commands.

- Add paginated documents, optimistic batch writes and source-atomic Markdown sync with explicit namespace-restricted pruning.

- Prepare extensible constructors and typed error categories; publish the bounded app worker and CLI JSON v1 with decimal string IDs.

- Offline prepared-query CLI demo with actual EmbeddingGemma outputs, original Markdown, checkpoint/reopen and generation provenance, available after registry installation.

### Migrating from 0.3

Use configuration/filter builders and wildcard branches for non-exhaustive public enums. CLI JSON IDs and sequences are decimal strings. Import the public `vecnook::app` worker rather than copying the example helper. Existing database and collection files retain their formats; see [compatibility](docs/compatibility.md).

## 0.3.0-beta.2 — 2026-10-06

- First crates.io release, with exact-version registry installation instructions and links to hosted API documentation.
- Retains the beta.1 Rust implementation and storage formats. The version and distribution documentation are updated; existing GitHub beta.1 source remains available.

## 0.3.0-beta.1 — 2026-10-06

- Windows persistence with explicit writable directory synchronization, stable/MSRV CI on three systems and a bounded Rust application query worker with restart coverage.
- Checked public API documentation, versioned Git installation and guarded registry publication workflow. Source package privacy checks exclude local plans, environments, datasets and generated files.

- Reproducible real-text embedding benchmark, independent cosine oracle and optional USearch comparison at a shared recall target. Added process interruption coverage for WAL writes, checkpoint and compaction.
- Typed document chunks, independently named collections, immutable embedding-space binding and indexed source/all-tag filters. Collection backups retain model identity.
- Local Markdown search demo with Ollama, source line ranges, model digest checks and restart persistence.
- CLI `search --json` with escaped UTF-8 metadata and full-precision distances.
- Unfiltered Auto search skips predicate scanning; exact metadata equality uses a maintained inverted index. Added explicit-ID subset search and filter evaluation counts.

## 0.2.0 — 2026-10-03

An embedded beta for Rust applications, licensed under MIT.

- Added persisted squared L2, cosine, and negative inner product metrics. Cosine keeps original coordinates and caches norms; zero vectors are rejected.
- Added predicate filtering and Exact/Hnsw/Auto strategies. Reports include eligible count and execution reason. Auto uses exact search for small candidate sets and repairs insufficient HNSW result counts.
- Added ordered atomic Put/Delete batches with full input preflight, one synced WAL frame, and one sequence per batch.
- Added a checkpoint graph cache with snapshot binding, CRC, bounds, and structural validation. Missing or damaged caches rebuild from authoritative records.
- Added independent backups to new directories and explicit threshold-based checkpoint/compaction maintenance.
- Added bounded fvecs loading and file-based recall/latency evaluation.
- Added Linux/macOS CI with stable Rust and Rust 1.89, contribution instructions, and a reproducible bug report template.

### Breaking changes and storage compatibility

- Renamed the Cargo package, library, and executable from `vector` to `vecnook`.
- Added `metric` to `Config` and `BenchConfig`, and execution details to `SearchReport`. Use constructors/defaults when updating config literals.
- Renamed recovery counters to `replayed_frames` and `skipped_frames`; a batch counts as one frame.
- CLI search now defaults to Auto. Use `hnsw` explicitly to preserve forced approximate execution.
- Reads legacy v1 L2 snapshots and single-operation WAL frames. New snapshots use v2, and batches use a new WAL opcode; 0.1 cannot open these new formats. Keep an independent pre-upgrade copy before changing versions.

## 0.1.0 — 2026-10-02

Initial Rust standard-library implementation: squared L2, exact Top-K, HNSW, CRUD, WAL recovery, checksummed snapshots, file locking, compaction, a CLI shell, and synthetic benchmarks.
