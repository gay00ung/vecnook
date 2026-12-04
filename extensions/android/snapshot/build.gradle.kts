import java.nio.file.Files
import java.nio.file.StandardCopyOption
import org.jetbrains.kotlin.gradle.dsl.JvmTarget

plugins {
    id("com.android.library")
    id("org.jetbrains.kotlin.android")
}

val minimumSdk = 26
val nativeOutput = layout.buildDirectory.dir("generated/jniLibs")
val cargoTarget = layout.buildDirectory.dir("cargo")
val adapter = rootProject.projectDir
val core = adapter.resolve("../..")
val sdkNdk = androidComponents.sdkComponents.ndkDirectory
val cargo = providers.environmentVariable("VECNOOK_CARGO").orElse("cargo")

android {
    namespace = "io.vecnook.android"
    compileSdk = 36

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    ndkVersion = "28.2.13676358"

    defaultConfig {
        minSdk = minimumSdk
        ndk.abiFilters.add("arm64-v8a")
        consumerProguardFiles("consumer-rules.pro")
    }
    sourceSets.getByName("main").jniLibs.srcDir(nativeOutput)
}

val buildRust = tasks.register<Exec>("buildRust") {
    inputs.files(
        adapter.resolve("Cargo.toml"),
        adapter.resolve("Cargo.lock"),
        adapter.resolve("src"),
        core.resolve("Cargo.toml"),
        core.resolve("Cargo.lock"),
        core.resolve("src"),
    )
    inputs.property("ndkDirectory", sdkNdk.map { it.asFile.absolutePath })
    inputs.property("cargo", cargo)
    inputs.property("minimumSdk", minimumSdk)
    outputs.dir(nativeOutput)

    doFirst {
        val os = System.getProperty("os.name").lowercase()
        val host = when {
            os.startsWith("mac") -> "darwin-x86_64"
            os.startsWith("linux") -> "linux-x86_64"
            else -> throw GradleException("Build the Android Rust adapter on macOS or Linux x86-64")
        }
        val linker = sdkNdk.get().asFile.resolve(
            "toolchains/llvm/prebuilt/$host/bin/aarch64-linux-android$minimumSdk-clang",
        )
        check(linker.isFile) { "Android NDK linker was not found at $linker" }
        environment("CARGO_TARGET_AARCH64_LINUX_ANDROID_LINKER", linker.absolutePath)
        environment(
            "CARGO_TARGET_AARCH64_LINUX_ANDROID_RUSTFLAGS",
            "-C link-arg=-Wl,-z,max-page-size=16384",
        )
        commandLine(
            cargo.get(), "+1.89.0", "build", "--locked", "--release", "--lib",
            "--manifest-path", adapter.resolve("Cargo.toml").absolutePath,
            "--target", "aarch64-linux-android",
            "--target-dir", cargoTarget.get().asFile.absolutePath,
        )
    }

    doLast {
        val source = cargoTarget.get().asFile
            .resolve("aarch64-linux-android/release/libvecnook_android.so").toPath()
        val destination = nativeOutput.get().asFile
            .resolve("arm64-v8a/libvecnook_android.so").toPath()
        Files.createDirectories(destination.parent)
        Files.copy(source, destination, StandardCopyOption.REPLACE_EXISTING)
    }
}

tasks.named("preBuild").configure {
    dependsOn(buildRust)
}

kotlin {
    compilerOptions.jvmTarget.set(JvmTarget.JVM_17)
}
