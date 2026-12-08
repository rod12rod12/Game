[app]
title = Dungeon
package.name = dungeon
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0

# ЖЕЛЕЗОБЕТОННЫЕ НАСТРОЙКИ (без них падает)
android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
android.permissions = INTERNET
p4a.branch = master
