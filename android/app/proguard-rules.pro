# R8 rules for the release build. Flutter and its plugins ship their own
# consumer rules; this file only adds app-level hardening.

# Strip android.util.Log calls from Java/Kotlin code in release.
-assumenosideeffects class android.util.Log {
    public static int v(...);
    public static int d(...);
    public static int i(...);
}

# Flutter references Play Core (deferred components) which this app does not use.
-dontwarn com.google.android.play.core.**

# Keep line numbers for readable Play Console crash reports, but hide file names.
-keepattributes LineNumberTable
-renamesourcefileattribute SourceFile
