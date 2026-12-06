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

## Completed RC1 validation

The checked source commit 78997438d758d4fd4deb8b4624c900c26c22f729 and its normal merge 9940a1b5c9c5a3ca85ea43414ba395baad8f016e
have the same tree. Three source-only workloads completed their own 24-hour
core, native session/cache and Python session runs.

Public core archive SHA-256 is 28cc75d00bed89d6313ea1bdb1d65eaae2ca1058d2508cb247110245bd3f259a.
Public companion archive SHA-256 is 3705deb62bb8aaa0ceb6e7ecce3a8d01ad9f0e9e80825b4c5401e960d3a6a2ee.

| Actual registry workload | Own seconds | Verified count |
| --- | ---: | ---: |
| Core acknowledged mutations | 86400.607325 | 189,330 |
| Native session requests | 86400.220268 | 1,334,267 |
| Python session requests | 86400.087974 | 1,620,184 |
| Mapped record checks | 86400.017791 | 138,458,088 |

The mapped reader observed 354
generations and verified the final core publisher receipt.

The remote annotated tag object 7cb7e9a210244c63fd8d23c1350fd0b4f4eb60bc resolves to 9940a1b5c9c5a3ca85ea43414ba395baad8f016e.
Both fresh-cache tag installations passed. The installed registry CLI matched
neighbor ordering, original metadata and f64 distance bits for exact and filtered
queries in the snapshot session and batch commands. All 71 document tests
passed. The isolated Python 1.11.5rc1 wheel passed with the exact registry CLI.

[Tag CI](https://github.com/gay00ung/vecnook/actions/runs/47619092780)
verified both packages with Rust 1.89 and stable on Linux x64, macOS ARM64,
Windows 11 ProductType 1 ARM64 NTFS and Windows Server ProductType 3 x64 NTFS.
[Native archive CI](https://github.com/gay00ung/vecnook/actions/runs/47619092779)
supplied four core and four companion archives with executable receipts.

The official core and paired gates verified the exact public archives and
completed workload receipts. The [checked 1.11.5 RC1](https://github.com/gay00ung/vecnook/releases/tag/v1.11.5-rc.1) has 79 assets
with verified server sizes and digests, independent unauthenticated downloads
and 78 SHA256SUMS entries.

Stable 1.11.5 has a separate version and documentation promotion with normal
PR and main CI, candidate-equivalence checks, actual registry and tag installs,
and verification of the published assets.
