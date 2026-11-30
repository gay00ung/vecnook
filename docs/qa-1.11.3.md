# 1.11.3 candidate QA

With `docs-sync --chunker markdown-v1`, a short fenced Markdown block could
be divided at a heading inside the fence. The public 1.11.1 and 1.11.2 RC1
CLIs reproduced the split with different and shorter inner markers. The
fix keeps the opening marker and its length until a matching closing line.
The CLI regression checks both cases and a line with trailing content.
It checks the original UTF-8 text and line spans before and after the closer.

Core `1.11.3-rc.1`, optional companion `0.1.12-rc.1` and Python wheel
`1.11.3rc1` form the candidate. The default `bytes-v1` chunker, storage,
search, full-segment mmap, Rust 1.89 support and original f32 records remain
compatible. An explicit sync can update the chunks in affected files.

## Source candidate

- Package the exact clean candidate with Rust 1.89 and verify the fresh CLI
  and library consumers. Run 70 document tests on checkout and packaged CLIs.
  Check the fence regression, JSONL round trips and rejection rules, prune,
  SQLite and HTML, the Node app and isolated Python wheel.
- Run independent core, native cache/session and Python session workloads.
  Each run needs its own 86,400 seconds, at least 100,000 verified operations,
  successful exit, exact archive and binary identities, and lifecycle evidence.

## Registry and stable promotion

Follow [releasing](releasing.md) and [release readiness](release-readiness.md).
After normal PR and clean main CI, publish and independently download the core.
Use that exact core and checksum to package and verify the actual companion.
Pass the actual paired archive gate before publishing the companion.

Run four independent actual registry workloads with their own duration, count,
exit, archive and lifecycle checks. Bind the mapped reader to the final
successful core publisher receipt. Test both registry packages in fresh CLI
and library consumers with Rust 1.89 and stable on Linux x64, macOS ARM64,
Windows 11 ProductType 1 ARM64 NTFS and Windows Server ProductType 3 x64 NTFS.
Check the isolated wheel with the installed public CLI, exact docs.rs pages,
remote annotated tag installations, tag CI and eight native executables.
Verify every public asset digest and size, plus independent downloads and
SHA256SUMS. Stable promotion has separate PR and main CI, package equivalence,
core-first publication and final public asset verification.

## Completed RC1 validation

The checked source commit was 58437a109f5943cbb9d915ab1ef3112ae1bf74ba. Normal merge preserved its tree at d8a60b47255c6c27b9df080edc21c9b66317d33a. Source-only mixed core, native session/cache and Python session runs each completed their own 24-hour gates before publication. These records remain separate from the public-package runs below.

Public core archive SHA-256 is 6553404be0b4af6c3d37d1004da1d11055c634a41a1750c11238cedb059633df. Public companion archive SHA-256 is 9a1c211c09048f6d89b287397bf411124ca47e37540bda584a77dbcc0861425d.

| Actual registry workload | Own seconds | Verified count |
| --- | ---: | ---: |
| Core acknowledged mutations | 86400.301650 | 189,367 |
| Native session requests | 86400.191735 | 1,347,430 |
| Python session requests | 86401.113647 | 1,643,602 |
| Mapped record checks | 86400.098403 | 139,138,335 |

All four original runs completed with exit 0 and their own duration/count/lifecycle/identity evidence. The mapped reader observed 353 generations and bound the final completed core publisher receipt.

The remote annotated v1.11.3-rc.1 tag object 4e14983d9e96a9dbfa8251e770be576dfb7e7662 resolves to d8a60b47255c6c27b9df080edc21c9b66317d33a. Separate fresh-cache tag installations passed all 70 document tests including the Markdown fence regression, eight SQLite and nine HTML tests, the JSONL byte and document export limits, max-f32 restore and prune regressions, the Node.js app suite and the companion demo.

[Tag CI](https://github.com/gay00ung/vecnook/actions/runs/46382074914) verified eight actual registry CLI/library jobs for each package with Rust 1.89 and stable on Linux x64, macOS ARM64, actual Windows 11 ProductType 1 ARM64 NTFS and Windows Server ProductType 3 x64 NTFS. [Native archive CI](https://github.com/gay00ung/vecnook/actions/runs/46382075216) supplied four core and four companion archives with extracted executable receipts.

The official core and paired release gates passed on these exact archives and completed receipts. Every core job ran 70 document tests, including the Markdown fence regression, eight SQLite and nine HTML tests, with checkout, packaged and actual registry CLIs. The installed Python 1.11.3rc1 wheel imported/exported SQLite and HTML documents through the actual registry CLI and passed the 512 MiB byte-limit rejection and small JSONL round trip. It restored full-u64 IDs, maximum positive and negative finite f32 values and signed-zero bits. The registry CLI also passed the named Markdown fence regression. The [public RC1 release](https://github.com/gay00ung/vecnook/releases/tag/v1.11.3-rc.1) contains 79 verified assets: all server digests and sizes, independent unauthenticated downloads and 78 SHA256SUMS rows passed.

Stable 1.11.3 promotion changes package/dependency versions, lockfiles and release documentation. It still requires its own normal PR/main CI, candidate-equivalence gates, core-first publication, real companion Cargo verification against that public core, registry/tag installations, docs.rs, wheel/native assets and final public-download audit. Candidate completion alone does not approve a stable publication.
