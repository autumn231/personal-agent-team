# Gradle Dual Cache Configuration

On a small build machine, two Gradle caches deliver most of the build-speed gain: the **configuration cache** skips repeated configuration-phase work, and the **build cache** reuses task outputs for identical inputs. This note is the configuration companion to [AND2](../docs/03-android-profile.md#and2-build-cache-configuration).

## Configuration Snippet

Add to the project-level `gradle.properties`:

```properties
# Configuration cache: roll out in report mode first; enforce after the
# report is clean.
org.gradle.configuration-cache=true
org.gradle.configuration-cache.problems=warn

# Local build cache: reuse task outputs across builds.
org.gradle.caching=true

# Size the daemon and parallelism to a small machine, and let the daemon
# exit when idle.
org.gradle.parallel=true
org.gradle.jvmargs=-Xmx2g
# The Kotlin compile daemon is a separate JVM and is NOT covered by
# org.gradle.jvmargs; cap it separately.
kotlin.daemon.jvmargs=-Xmx1g
org.gradle.workers.max=3
org.gradle.daemon.idletimeout=600000
```

To keep the caches on a data disk that survives cleanups, use one of the two supported mechanisms. Note: no `org.gradle.cache.directory` property exists; a properties entry under that name is silently ignored.

```bash
# Option A: move the whole Gradle user home (dependency cache, build-cache
# metadata, and daemon state all reside under it) via the environment
# variable.
export GRADLE_USER_HOME=<path-to-persistent-dir>/.gradle
```

```groovy
// Option B: settings.gradle(.kts) — relocate only the local build cache.
buildCache {
    local {
        directory = file('<path-to-persistent-cache-dir>')
    }
}
```

## Rollout Notes

1. **Report mode first.** Enable the configuration cache with `problems=warn`, run one full build, and read the report.
2. **Work around at task granularity; do not disable globally.** Configuration-cache compatibility is decided per task, not per module; no module-level exemption exists. For a task that cannot run with the cache, declare `notCompatibleWithConfigurationCache("<reason>")` on that task, or pass `--no-configuration-cache` for a single invocation, instead of switching the cache off globally.
3. **Enforce when clean.** Once the report is clean, remove the `problems=warn` line so incompatibilities fail the build.
4. **Clean outputs, never the caches.** Routine cleanup removes build outputs and temporary files; the dependency store and both caches are retained. Re-downloading dependencies is the most common avoidable cost on a small machine.
