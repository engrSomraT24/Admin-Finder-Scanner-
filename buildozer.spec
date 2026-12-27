[app]
title = X2.0 HacKbar Finder
package.name = hackbarfinder
package.domain = org.sigmateam
source.dir = .
source.include_exts = py,txt,png
version = 1.0.0
requirements = python3,kivy,requests,beautifulsoup4,urllib3,chardet,idna,certifi
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/assets/icon.png
presplash.filename = %(source.dir)s/assets/banner.png
android.permissions = INTERNET,ACCESS_NETWORK_STATE
android.accept_sdk_license = True
android.archs = arm64-v8a
android.api = 36
android.minapi = 24
android.ndk = 28c
p4a.branch = develop

[buildozer]
log_level = 2
warn_on_root = 0
