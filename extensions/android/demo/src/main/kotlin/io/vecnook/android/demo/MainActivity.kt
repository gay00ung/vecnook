package io.vecnook.android.demo

import android.app.Activity
import android.os.Bundle
import android.os.SystemClock
import android.text.InputType
import android.view.WindowInsets
import android.widget.Button
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.TextView
import io.vecnook.android.Snapshot
import io.vecnook.android.SnapshotHit
import java.io.File
import java.nio.file.Files
import java.util.Locale
import java.util.concurrent.Executors

class MainActivity : Activity() {
    private val executor = Executors.newSingleThreadExecutor()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        val padding = (20 * resources.displayMetrics.density).toInt()
        val content = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(padding, padding, padding, padding)
        }
        val scroll = ScrollView(this).apply {
            addView(content)
            setOnApplyWindowInsetsListener { view, insets ->
                if (android.os.Build.VERSION.SDK_INT >= 30) {
                    val bars = insets.getInsets(WindowInsets.Type.systemBars())
                    view.setPadding(bars.left, bars.top, bars.right, bars.bottom)
                }
                insets
            }
        }
        val filter = EditText(this).apply {
            hint = "Exact metadata filter"
            setText("팀-a 🔎")
            inputType = InputType.TYPE_CLASS_TEXT
            setSingleLine()
        }
        val start = Button(this).apply { text = "Search snapshot" }
        val result = TextView(this).apply {
            textSize = 16f
            setTextIsSelectable(true)
        }
        content.addView(filter)
        content.addView(start)
        content.addView(result)
        setContentView(scroll)

        start.setOnClickListener {
            val metadata = filter.text.toString()
            start.isEnabled = false
            result.text = "Searching…"
            executor.execute {
                val report = try {
                    search(metadata)
                } catch (error: Exception) {
                    "Snapshot search failed\n" + (error.message ?: error.javaClass.simpleName)
                }
                runOnUiThread {
                    if (!isDestroyed) {
                        result.text = report
                        start.isEnabled = true
                    }
                }
            }
        }
    }

    override fun onDestroy() {
        executor.shutdown()
        super.onDestroy()
    }

    private fun search(metadata: String): String {
        val directory = installSnapshot()
        val openStarted = SystemClock.elapsedRealtimeNanos()
        Snapshot.open(directory).use { snapshot ->
            val openNanos = SystemClock.elapsedRealtimeNanos() - openStarted
            val query = FloatArray(snapshot.dimensions).apply { this[0] = 1f }
            val firstStarted = SystemClock.elapsedRealtimeNanos()
            val matches = snapshot.searchExact(query, 3)
            val firstNanos = SystemClock.elapsedRealtimeNanos() - firstStarted
            val filtered = snapshot.searchExact(query, 3, metadata)
            val warm = LongArray(24) {
                val started = SystemClock.elapsedRealtimeNanos()
                snapshot.searchExact(query, 3)
                SystemClock.elapsedRealtimeNanos() - started
            }.sorted()
            return buildString {
                appendLine("Exact results")
                matches.forEach { appendLine(formatHit(it)) }
                appendLine()
                appendLine("Metadata filter: $metadata")
                if (filtered.isEmpty()) appendLine("No matches")
                filtered.forEach { appendLine(formatHit(it)) }
                appendLine()
                appendLine("Open: ${milliseconds(openNanos)} ms")
                appendLine("First query: ${milliseconds(firstNanos)} ms")
                append("Repeat p95 (24): ${milliseconds(warm[22])} ms")
            }
        }
    }

    private fun formatHit(hit: SnapshotHit): String =
        "${hit.id} · ${hit.distance} · ${hit.metadata}"

    private fun milliseconds(nanos: Long): String =
        String.format(Locale.ROOT, "%.2f", nanos / 1_000_000.0)

    private fun installSnapshot(): File {
        val destination = File(filesDir, "snapshot")
        if (destination.isDirectory) return destination
        val staging = Files.createTempDirectory(filesDir.toPath(), "snapshot-staging-").toFile()
        try {
            copyAssets("snapshot", staging)
            check(staging.renameTo(destination) || destination.isDirectory) {
                "Could not install the published snapshot"
            }
            return destination
        } finally {
            if (staging.isDirectory) staging.deleteRecursively()
        }
    }

    private fun copyAssets(path: String, destination: File) {
        val entries = assets.list(path).orEmpty()
        if (entries.isEmpty()) {
            assets.open(path).use { input ->
                destination.outputStream().use { output -> input.copyTo(output) }
            }
        } else {
            check(destination.mkdirs() || destination.isDirectory)
            entries.forEach { name ->
                copyAssets("$path/$name", File(destination, name))
            }
        }
    }
}
