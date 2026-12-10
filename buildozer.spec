[app]
title = JARVIS ULTRON
package.name = ultron
package.domain = ai.venice
source.dir = .
source.include_exts = py,png,jpg,ttf,atlas
source.exclude_dirs = bin,.buildozer,.git,.github,__pycache__,dist,build
version = 24.7.0
requirements = python3,kivy,pillow,psutil,urllib3,certifi,chardet,idna,yt-dlp,qrcode,bip_utils,ecdsa
orientation = all
fullscreen = 0
android.permissions = INTERNET,ACCESS_NETWORK_STATE,WRITE_SETTINGS,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE,MANAGE_EXTERNAL_STORAGE
android.api = 33
android.minapi = 24
android.ndk_api = 24
android.archs = arm64-v8a,armeabi-v7a
android.accept_sdk_license = True
android.allow_backup = True
p4a.branch = develop
android.release_artifact = apk

[buildozer]
log_level = 2
warn_on_root = 1
