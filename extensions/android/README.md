# Vecnook Android snapshots

The optional Android library opens an existing immutable Vecnook generation store on
ARM64 Android (API 26+) and exposes exact search to Kotlin. Create and publish the
snapshot on a supported desktop host, then copy the complete store into an
app-private directory. Keep its files in place until all readers close.
Each search forwards the original `FloatArray` to the Rust core and returns the core
ordering, decimal unsigned IDs, f64 distances, and original UTF-8 metadata.

Call the API from a worker thread. Opening a snapshot validates the files and
pins one generation. Reuse the open handle for repeated searches, then close it.

```kotlin
Snapshot.open(File(context.filesDir, "snapshot")).use { snapshot ->
    val hits = snapshot.searchExact(vector, topK = 10, metadataEquals = "team-a")
    for (hit in hits) {
        println("${hit.id} ${hit.distance} ${hit.metadata}")
    }
}
```

Pass `null` to include all metadata values. An empty string matches only empty
metadata. Invalid vector lengths, nonfinite coordinates and out-of-range result
counts raise `IllegalArgumentException`. Storage and integrity errors raise
`IOException`. A search that already acquired the generation may finish if
another thread closes the handle.

The core feature `android-snapshot` permits existing-store opens only on ARM64
Android. Writers and persistent cache creation retain the desktop platform
requirements. The Android adapter acquires shared kernel locks for publication
and generation leases. JNI and its dependencies live in this optional library.

## Build the AAR

Use Gradle 8.14.3, JDK 17, Android SDK Platform 36 and NDK 28.2.13676358 on macOS
or Linux x64. Set `ANDROID_HOME` to the SDK path. Install the Android standard
library for Rust 1.89.0, then build the AAR from the repository root.

```sh
rustup target add --toolchain 1.89.0 aarch64-linux-android
gradle -p extensions/android :snapshot:assembleRelease
```

The AAR is written to `extensions/android/snapshot/build/outputs/aar/`. Add it as
an Android library dependency. Its native library supports the `arm64-v8a` ABI.
If Cargo is outside your PATH, point `VECNOOK_CARGO` to its executable.

## Run the demo

Publish a small fixture on a desktop host. Include a wide ID and different
metadata values to see unsigned ordering and exact filtering in the app.

```sh
work="$(mktemp -d)"
cargo build --locked --bin vecnook
cli="$PWD/target/debug/vecnook"
"$cli" init "$work/db" 2
"$cli" put "$work/db" 1 1,0 "팀-a 🔎"
"$cli" put "$work/db" 2 1,0 "team-b"
"$cli" put "$work/db" 18446744073709551615 1,-0 "팀-a 🔎"
"$cli" snapshot-publish "$work/db" "$work/store" android-fixture
gradle -p extensions/android -PvecnookSnapshot="$work/store" :demo:assembleDebug
```

Install `extensions/android/demo/build/outputs/apk/debug/demo-debug.apk` on an
ARM64 device and tap **Search snapshot**. The demo copies the bundled fixture to
its private directory. It runs the same top-three search with and without the
metadata filter and shows the open time, first-query time and repeat p95. The
query has a 1 in its first coordinate and zeros elsewhere.
