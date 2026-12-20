[app]
title = Yoride
package.name = yoride
package.domain = id.yoride
source.dir = .
icon.filename = icon.png
source.include_exts = py,png,jpg,kv
version = 1.0.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0

android.permissions = INTERNET,ACCESS_NETWORK_STATE
android.api = 35
android.minapi = 23
android.archs = arm64-v8a
android.allow_backup = False

[buildozer]
log_level = 2
warn_on_root = 1
android.skip_update = True
android.accept_sdk_license = True
android.sdk_path = /usr/local/lib/android/sdk
