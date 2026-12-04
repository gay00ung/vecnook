#![cfg(all(target_os = "android", target_arch = "aarch64"))]

use jni::JNIEnv;
use jni::objects::{JFloatArray, JObject, JString, JValue};
use jni::sys::{jint, jlong, jobjectArray};
use std::collections::HashMap;
use std::fs::File;
use std::io;
use std::os::fd::AsRawFd;
use std::panic::{AssertUnwindSafe, catch_unwind};
use std::path::Path;
use std::ptr;
use std::sync::{Arc, Mutex, MutexGuard, OnceLock};
use vecnook::generation::{ScalarKernel, Snapshot};

const HIT_CLASS: &str = "io/vecnook/android/SnapshotHit";

#[derive(Default)]
struct Sessions {
    last_id: jlong,
    snapshots: HashMap<jlong, Arc<Snapshot>>,
}

static SESSIONS: OnceLock<Mutex<Sessions>> = OnceLock::new();

enum Failure {
    InvalidInput(&'static str),
    Closed,
    SessionRegistry,
    Engine(vecnook::Error),
    Jni(jni::errors::Error),
}

impl From<vecnook::Error> for Failure {
    fn from(error: vecnook::Error) -> Self {
        Self::Engine(error)
    }
}

impl From<jni::errors::Error> for Failure {
    fn from(error: jni::errors::Error) -> Self {
        Self::Jni(error)
    }
}

fn sessions() -> Result<MutexGuard<'static, Sessions>, Failure> {
    SESSIONS
        .get_or_init(Mutex::default)
        .lock()
        .map_err(|_| Failure::SessionRegistry)
}

fn snapshot(handle: jlong) -> Result<Arc<Snapshot>, Failure> {
    sessions()?
        .snapshots
        .get(&handle)
        .cloned()
        .ok_or(Failure::Closed)
}

fn lock_shared(file: &File) -> io::Result<()> {
    loop {
        // SAFETY: the borrowed File keeps the descriptor valid through flock.
        if unsafe { libc::flock(file.as_raw_fd(), libc::LOCK_SH) } == 0 {
            return Ok(());
        }
        let error = io::Error::last_os_error();
        if error.kind() != io::ErrorKind::Interrupted {
            return Err(error);
        }
    }
}

fn jni_call<'local, T>(
    mut env: JNIEnv<'local>,
    fallback: T,
    action: impl FnOnce(&mut JNIEnv<'local>) -> Result<T, Failure>,
) -> T {
    let (class, message) = match catch_unwind(AssertUnwindSafe(|| action(&mut env))) {
        Ok(Ok(value)) => return value,
        Ok(Err(Failure::InvalidInput(message))) => {
            ("java/lang/IllegalArgumentException", message.into())
        }
        Ok(Err(Failure::Closed)) => (
            "java/lang/IllegalStateException",
            "Snapshot is closed".into(),
        ),
        Ok(Err(Failure::SessionRegistry)) => (
            "java/lang/IllegalStateException",
            "Snapshot session registry is unavailable".into(),
        ),
        Ok(Err(Failure::Engine(error))) if error.kind() == vecnook::ErrorKind::InvalidInput => {
            ("java/lang/IllegalArgumentException", error.to_string())
        }
        Ok(Err(Failure::Engine(error))) => ("java/io/IOException", error.to_string()),
        Ok(Err(Failure::Jni(error))) => ("java/lang/IllegalStateException", error.to_string()),
        Err(_) => (
            "java/lang/IllegalStateException",
            "Unexpected snapshot failure".into(),
        ),
    };
    if matches!(env.exception_check(), Ok(false)) {
        let _ = env.throw_new(class, message);
    }
    fallback
}

#[unsafe(no_mangle)]
pub extern "system" fn Java_io_vecnook_android_NativeBridge_open(
    env: JNIEnv<'_>,
    _receiver: JObject<'_>,
    path: JString<'_>,
) -> jlong {
    jni_call(env, 0, |env| {
        if path.as_raw().is_null() {
            return Err(Failure::InvalidInput("Snapshot path is required"));
        }
        let path: String = env.get_string(&path)?.into();
        if !Path::new(&path).is_absolute() {
            return Err(Failure::InvalidInput("Snapshot path must be absolute"));
        }
        let snapshot = Arc::new(Snapshot::open_android(path, lock_shared)?);
        let mut sessions = sessions()?;
        let id = sessions
            .last_id
            .checked_add(1)
            .ok_or(Failure::SessionRegistry)?;
        sessions.snapshots.insert(id, snapshot);
        sessions.last_id = id;
        Ok(id)
    })
}

#[unsafe(no_mangle)]
pub extern "system" fn Java_io_vecnook_android_NativeBridge_dimensions(
    env: JNIEnv<'_>,
    _receiver: JObject<'_>,
    handle: jlong,
) -> jint {
    jni_call(env, 0, |_| Ok(snapshot(handle)?.space().dimensions as jint))
}

#[unsafe(no_mangle)]
pub extern "system" fn Java_io_vecnook_android_NativeBridge_searchExact(
    env: JNIEnv<'_>,
    _receiver: JObject<'_>,
    handle: jlong,
    query: JFloatArray<'_>,
    top_k: jint,
    metadata_equals: JString<'_>,
) -> jobjectArray {
    jni_call(env, ptr::null_mut(), |env| {
        let snapshot = snapshot(handle)?;
        if query.as_raw().is_null() {
            return Err(Failure::InvalidInput("Query vector is required"));
        }
        let dimensions = snapshot.space().dimensions;
        if env.get_array_length(&query)? as usize != dimensions {
            return Err(Failure::InvalidInput(
                "Query dimension does not match the snapshot",
            ));
        }
        let top_k = usize::try_from(top_k)
            .map_err(|_| Failure::InvalidInput("Result count must be nonnegative"))?;
        let mut vector = vec![0.0; dimensions];
        env.get_float_array_region(&query, 0, &mut vector)?;
        let report = if metadata_equals.as_raw().is_null() {
            snapshot.search_exact(&vector, top_k)?
        } else {
            let expected: String = env.get_string(&metadata_equals)?.into();
            snapshot.search_filtered(&vector, top_k, &ScalarKernel, |_, metadata| {
                metadata == expected
            })?
        };

        let class = env.find_class(HIT_CLASS)?;
        let results =
            env.new_object_array(report.neighbors.len() as jint, &class, JObject::null())?;
        for (index, hit) in report.neighbors.into_iter().enumerate() {
            env.with_local_frame(4, |env| -> jni::errors::Result<()> {
                let id = env.new_string(hit.id.to_string())?;
                let metadata = env.new_string(&hit.metadata)?;
                let item = env.new_object(
                    &class,
                    "(Ljava/lang/String;DLjava/lang/String;)V",
                    &[
                        JValue::Object(id.as_ref()),
                        JValue::Double(hit.distance),
                        JValue::Object(metadata.as_ref()),
                    ],
                )?;
                env.set_object_array_element(&results, index as jint, item)
            })?;
        }
        Ok(results.into_raw())
    })
}

#[unsafe(no_mangle)]
pub extern "system" fn Java_io_vecnook_android_NativeBridge_close(
    env: JNIEnv<'_>,
    _receiver: JObject<'_>,
    handle: jlong,
) {
    jni_call(env, (), |_| {
        let snapshot = sessions()?.snapshots.remove(&handle);
        drop(snapshot);
        Ok(())
    });
}
