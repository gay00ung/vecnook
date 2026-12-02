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
