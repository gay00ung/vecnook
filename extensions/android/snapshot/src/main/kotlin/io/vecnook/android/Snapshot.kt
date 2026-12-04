package io.vecnook.android

import java.io.File
import java.io.IOException
import java.util.concurrent.atomic.AtomicLong

/** One exact result. The ID is an unsigned decimal string and the distance is an f64. */
data class SnapshotHit(val id: String, val distance: Double, val metadata: String)

/**
 * A pinned, read-only generation. Call from a worker thread and close when finished.
 * Keep the published files in an app-private directory while any reader is open.
 */
class Snapshot private constructor(handle: Long) : AutoCloseable {
    private val handle = AtomicLong(handle)

    val dimensions: Int
        get() = NativeBridge.dimensions(openHandle())

    /**
     * Rank original vectors by exact distance, then unsigned ID.
     * A null [metadataEquals] includes all records. Other values require exact equality.
     */
    @Throws(IOException::class)
    fun searchExact(
        query: FloatArray,
        topK: Int,
        metadataEquals: String? = null,
    ): List<SnapshotHit> = NativeBridge.searchExact(openHandle(), query, topK, metadataEquals).asList()

    /** In-flight calls that retained the generation may finish after close. */
    override fun close() {
        val previous = handle.getAndSet(0)
        if (previous != 0L) NativeBridge.close(previous)
    }

    private fun openHandle(): Long = handle.get().also {
        check(it != 0L) { "Snapshot is closed" }
    }

    companion object {
        @Throws(IOException::class)
        fun open(directory: File): Snapshot = Snapshot(NativeBridge.open(directory.absolutePath))
    }
}

internal object NativeBridge {
    init {
        System.loadLibrary("vecnook_android")
    }

    external fun open(path: String): Long
    external fun dimensions(handle: Long): Int
    external fun searchExact(
        handle: Long,
        query: FloatArray,
        topK: Int,
        metadataEquals: String?,
    ): Array<SnapshotHit>
    external fun close(handle: Long)
}
