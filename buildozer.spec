[app]
title = INCE VOICE
package.name = incevoice
package.domain = org.opik.incevoice
source.dir = .
source.include_exts = py,png,jpg
version = 1.0
requirements = python3==3.12.7,kivy
orientation = portrait
fullscreen = 0
android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a,armeabi-v7a
android.sdk = 33
android.build_tools_version = 33.0.0
android.accept_sdk_license = True
icon.filename = logo-ince.png

# INI PENTING: kunci p4a ke versi stabil
p4a.fork = kivy
p4a.branch = v2024.01.21
p4a.bootstrap = sdl2

[buildozer]
log_level = 2
