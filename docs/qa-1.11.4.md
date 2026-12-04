# 1.11.4 candidate QA

Core 1.11.2 and 1.11.3 successfully exported a synthetic 4,096-coordinate
document with a 134,355-byte JSONL row. Restore refused the row above 128 KiB
before creating a destination. The fix shares a 192 KiB UTF-8 row bound across
export and import so that previously emitted wide valid rows can be restored.
The 10,000-document and 512 MiB archive bounds still apply.

The installed CLI regression checks a wide row with escaped text and numeric
attributes, exact f32 bits including signed zero, full-u64 ID and original
document fields. It checks a CRLF row at the boundary and one byte beyond it.
CLI JSON v1, native storage, default search and companion full-segment mmap
retain their contracts.

The candidate comprises core 1.11.4-rc.2, Python wheel 1.11.4rc2 and companion
0.1.13-rc.2. Use [releasing](releasing.md) and [release readiness](release-readiness.md).

The RC1 source runs completed. The Windows 11 ARM64 jobs on the RC1 merge
reported ReFS for the distribution directory, so the NTFS publication gate
stayed closed. RC2 routes Windows distribution builds, consumer data and
temporary files to a verified NTFS volume. Both Windows runners must record
NTFS in the receipts for the actual test directory.

## Source candidate

- Verify fresh CLI and library consumers from the clean Rust 1.89 package.
  Run the complete document suite, the named JSONL row regression, previous
  JSONL count and byte limits, Markdown fences, prune, HTML, SQLite, Node
  snapshot app and isolated wheel.
- Run independent core, native session and Python session workloads on the exact
  source package. Each needs 86,400 seconds of its own elapsed time, 100,000
  verified operations, exit 0 and matching archive, binary and lifecycle evidence.

## Public package and release verification

After normal PR and clean main CI, publish and independently download core.
Package and verify the actual companion against the public core's checksum and
pass the paired archive gate before publishing the companion.

Run four independent actual registry workloads. Use exact 24-hour durations,
counts, exits and lifecycle evidence, including the final core publisher
receipt bound to the mapped reader. Verify both packages with Rust 1.89 and
stable on Linux x64, macOS ARM64, Windows 11 ARM64 ProductType 1 NTFS and Windows
Server x64 ProductType 3 NTFS. Check both new registry consumers, the isolated
wheel, docs.rs, annotated remote tag installs and the matching tag CI. Audit
eight native executables and all public asset sizes, digests, unauthenticated
downloads and SHA256SUMS. Use separate stable promotion and actual stable
publication checks after candidate verification.

## Completed RC2 validation

The checked source commit 56c24fe70df0c1d1eb63e489d21f9d07b72d29fc and its normal merge dcd072472df13f5bb0ce2db2dd254e8e57503844
have the same tree. Three source-only workloads completed their own 24-hour
core, native session/cache and Python session runs.

Public core archive SHA-256 is bc3098deef8260a21b00b1cac9cc6a4cd2eef5b99afcd9918d046be708e91287.
Public companion archive SHA-256 is 6c900fc5fdc926eb0eb7c3a8f99986eb360b3b6c3a9de97b76e039ddd6331b62.

| Actual registry workload | Own seconds | Verified count |
| --- | ---: | ---: |
| Core acknowledged mutations | 86400.444347 | 189,090 |
| Native session requests | 86400.196734 | 1,352,020 |
| Python session requests | 86400.072328 | 1,637,041 |
| Mapped record checks | 86400.031888 | 139,019,730 |

The mapped reader observed 352
generations and verified the final core publisher receipt.

The remote annotated tag object d00ba66ccca6fe8c0c4f1896dd19df1536791d79 resolves to dcd072472df13f5bb0ce2db2dd254e8e57503844.
Both fresh-cache tag installations passed, including the named wide JSONL row
restore regression and all 71 document tests. The Python 1.11.4rc2 wheel
restored a wide row through the actual registry CLI.

[Tag CI](https://github.com/gay00ung/vecnook/actions/runs/47244061364)
verified both packages with Rust 1.89 and stable on Linux x64, macOS ARM64,
Windows 11 ProductType 1 ARM64 NTFS and Windows Server ProductType 3 x64 NTFS.
[Native archive CI](https://github.com/gay00ung/vecnook/actions/runs/47244061368)
supplied four core and four companion archives with executable receipts.

The official core and paired gates verified the exact public archives and
completed workload receipts. The [checked 1.11.4 RC2](https://github.com/gay00ung/vecnook/releases/tag/v1.11.4-rc.2) has 79 assets
with verified server sizes and digests, independent unauthenticated downloads
and 78 SHA256SUMS entries.

Stable 1.11.4 has a separate version and documentation promotion with normal
PR and main CI, candidate-equivalence checks, actual registry and tag installs,
and verification of the published assets.
