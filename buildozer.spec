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

# INI PENTING: kunci p4a ke versi stabil
p4a.fork = kivy
p4a.branch = v2024.01.21
p4a.bootstrap = sdl2
p4a.branch = master
android.api = 33
android.ndk = 25b
android.sdk = 33
orientation = portrait
icon.filename = logo-ince.png


android.minapi = 21
android.build_tools_version = 33.0.0
android.accept_sdk_license = True
android.archs = arm64-v8a,armeabi-v7a

[buildozer]
log_level = 2

