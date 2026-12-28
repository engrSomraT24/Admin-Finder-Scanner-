[app]
title = X2.0 SG HacKbar
package.name = sgx2hackbar
package.domain = org.sigmateam
source.dir = .
source.include_exts = py,ttf,json,png,jpg
version = 2.0
requirements = python3,kivy==2.3.0,pyjnius
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,ACCESS_NETWORK_STATE,ACCESS_WIFI_STATE
android.api = 33
android.minapi = 24
android.ndk = 25b
android.archs = arm64-v8a
android.allow_backup = False
android.copy_libs = 1
android.accept_sdk_license = True
p4a.bootstrap = sdl2
p4a.hook = 
android.logcat_filters = *:S python:D

[buildozer]
log_level = 2
warn_on_root = 1
