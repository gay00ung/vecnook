# vecnook-accel

Optional runtime-detected AVX2/NEON distance kernels and immutable-generation
memory mapping for Vecnook. The portable `vecnook` core remains dependency-free
and forbids unsafe code. This companion isolates its platform intrinsics and OS
mapping calls, supports Rust 1.89, and depends on one exact core release.

Pair `vecnook-accel 0.1.14` with exactly `vecnook 1.11.5`. The [checked 1.11.5 RC1](https://github.com/gay00ung/vecnook/releases/tag/v1.11.5-rc.1) records the full-segment mapped-reader and installed CLI checks. The [checked 1.11.4 RC2](https://github.com/gay00ung/vecnook/releases/tag/v1.11.4-rc.2) records the mapped-reader and installed CLI verification. The [checked 1.11.3 RC1](https://github.com/gay00ung/vecnook/releases/tag/v1.11.3-rc.1) records the mapped-reader and installed CLI verification. The [checked 1.11.2 RC1](https://github.com/gay00ung/vecnook/releases/tag/v1.11.2-rc.1) records the mapped-reader and installed CLI verification.
The [checked RC2](https://github.com/gay00ung/vecnook/releases/tag/v1.11.0-rc.2) records completed source/registry validation and the independent mapped-reader workload.
[1.11 candidate QA](https://github.com/gay00ung/vecnook/blob/20344cb7c5976969017cd1c20fa3f4e3eeea9409/docs/qa-1.11.md)

```bash
cargo install vecnook-accel --version '=0.1.14' --locked
vecnook-accel demo data/new-accel-demo
vecnook-accel search data/new-accel-demo 0,0,1 1 --sq8 2 --mmap
```

The demo requires a new directory and creates an independent `.backup` directory.
It checks original signed-zero/full-u64 values, old-reader pinning across a new
publication, original-f32 SQ8 reranking and backup. Search uses JSON v1 with IDs
and generation/sequence values encoded as decimal strings.

```toml
[dependencies]
vecnook = "=1.11.5"
vecnook-accel = "=0.1.14"
```

```rust,no_run
use vecnook::generation::{Snapshot, ScalarKernel};
use vecnook_accel::{AutoKernel, mapped_snapshot};

# fn main() -> vecnook::Result<()> {
let reader = Snapshot::open("data/generations")?;
// SAFETY: the application uses Publisher for every store change and prevents
// other programs from editing/truncating published segment files. Publisher
// creates new immutable files and honors reader pins until this view is dropped.
let mapped = unsafe { mapped_snapshot(reader) }?;
let kernel = AutoKernel::detect();
let query = vec![1.0; mapped.space().dimensions];
let reference = mapped.search_filtered(&query, 10, &ScalarKernel, |_, _| true)?;
let accelerated = mapped.search_filtered(&query, 10, &kernel, |_, _| true)?;
assert_eq!(reference.neighbors, accelerated.neighbors);
# Ok(())
# }
```

`mapped_snapshot` is unsafe: every mapped segment, including its file length,
must remain immutable until the returned reader is dropped. Read-only mappings
and cooperative reader pins cannot stop unrelated Unix processes from modifying
a file. Use positional-I/O `Snapshot` without this constructor when the application
cannot uphold that condition. Mapping checksums detect prior accidental damage;
they do not authenticate files or permit later mutation.

Mappings retain file handles and shared OS generation leases through unmapping.
Readers can remain on an old generation while a publisher creates a new one.
Garbage collection skips pinned generations; the OS releases a killed process's
lease. Do not directly remove or rename generation files.

SIMD is an explicit arithmetic opt-in. `AutoKernel::detect()` reports the actual
backend and falls back to scalar on unsupported CPUs. It preserves left-to-right
f64 additions of original f32 products/differences; no horizontal reassociation
or FMA changes rankings. This constraint can limit speedups. mmap can increase
full RSS as original pages become resident. SQ8 retains originals and adds derived
codes/parameters. Measure recall, code build/open time, latency and full RSS for
your workload; none of these options guarantees lower latency or memory.

`examples/consumer.rs` exercises a registry library consumer and restart.
`examples/engine_bench.rs` compares readers against an independent exact oracle;
`examples/accel_soak.rs` is a separate process reader for the paired mutation soak.
The core repository contains the checksum-bound distribution and release gates.
