[app]

title = Nebula Runner
package.name = nebularunner
package.domain = org.nebulagames
source.dir = .
source.include_exts = py,png,jpg,jpeg,webp,json,txt,md,dat,bin
source.include_patterns = data/*
source.exclude_exts = spec
source.exclude_dirs = tests, bin, .git, __pycache__, .buildozer
version = 1.0.0
requirements = python3,pygame
orientation = portrait
fullscreen = 1
android.permissions = VIBRATE

android.api = 33
android.minapi = 21
android.ndk = 25b
android.accept_sdk_license = True
android.archs = arm64-v8a
android.allow_backup = True
android.logcat_filters = *:S python:D
android.release_artifact = apk
android.debug_artifact = apk

icon.filename = %(source.dir)s/data/icon.png
presplash.filename = %(source.dir)s/data/icon.png

[buildozer]

log_level = 2
warn_on_root = 0
bin_dir = ./bin
