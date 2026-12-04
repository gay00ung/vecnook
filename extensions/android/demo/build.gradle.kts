import org.jetbrains.kotlin.gradle.dsl.JvmTarget

plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

val fixturePath = providers.gradleProperty("vecnookSnapshot").map { file(it) }
val fixtureAssets = layout.buildDirectory.dir("generated/snapshotAssets")
val bundleSnapshot = tasks.register<Sync>("bundleSnapshot") {
    from(fixturePath)
    into(fixtureAssets.map { it.dir("snapshot") })
}

android {
    namespace = "io.vecnook.android.demo"
    compileSdk = 36

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    defaultConfig {
        applicationId = "io.vecnook.android.demo"
        minSdk = 26
        targetSdk = 36
        versionCode = 1
        versionName = "0.1.0"
        ndk.abiFilters.add("arm64-v8a")
    }
    sourceSets.getByName("main").assets.srcDir(fixtureAssets)
}

val validateSnapshot = tasks.register("validateSnapshot") {
    doLast {
        val store = fixturePath.orNull
        check(store != null && store.resolve("CURRENT").isFile) {
            "Pass -PvecnookSnapshot=/path/to/a/published/snapshot when building the demo"
        }
    }
}
bundleSnapshot.configure { dependsOn(validateSnapshot) }
tasks.named("preBuild").configure { dependsOn(bundleSnapshot) }

dependencies {
    implementation(project(":snapshot"))
}

kotlin {
    compilerOptions.jvmTarget.set(JvmTarget.JVM_17)
}
