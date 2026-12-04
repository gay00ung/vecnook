# 1.11.5 candidate QA

The default snapshot file reader batches physically contiguous original records
in ascending ID order for exact searches. If a grouped positional read fails,
the reader checks the first record separately to preserve the point at which it
reports the error. A replacement segment reader follows the individual-record
path, including the optional companion's full-segment mmap.

The candidate comprises core 1.11.5-rc.1, Python wheel 1.11.5rc1 and companion
0.1.14-rc.1. Use [releasing](releasing.md) and [release readiness](release-readiness.md).

## Source candidate

- Verify exact search and metadata filters across adjacent, discontinuous
  and multi-segment records. Check the first read error in ID order, signed-zero
  coordinates, full-u64 IDs and original metadata. Run the installed
  `snapshot-session` and `snapshot-batch` entry points against an existing
  fixture and compare result ordering and f64 distance bits.
- Validate fresh-cache CLI and library consumers from the clean candidate
  archive, the Node snapshot example, isolated Python wheel and the full document
  suite. Run the prior wide JSONL restore, count and byte limits, Markdown fence,
  prune, HTML and SQLite tests.
- Run three independent core, native session and Python session workloads on
  the exact source package. Each needs 86,400 seconds of its own elapsed time,
  at least 100,000 verified operations, exit 0 and matching archive, binary and
  lifecycle records.

## Registry and public release

After standard PR and clean main CI, publish and independently download the
core archive. Package and verify the actual companion using the public core
with its exact checksum, then pass the paired archive gate before publishing
the companion.

Run four independent workloads using the actual registry packages. Verify
their own 24-hour durations, counts, exits and lifecycle evidence, including
the mapped reader's final publisher receipt. Run both Rust 1.89 and stable
on Linux x64, macOS ARM64, Windows 11 ARM64 ProductType 1 on NTFS and
Windows Server x64 ProductType 3 on NTFS. Confirm the filesystems used by the
actual test directories and temporary files.

Verify fresh CLI and library consumers, docs.rs, isolated Python wheel,
independent annotated-tag installs, tag CI and all eight native artifacts.
Compare public assets by server digest and size, independent unauthenticated
downloads and SHA256SUMS. Perform separate stable promotion and verify the
actual formal release and the paired packages before declaring it complete.
