[app]

title = My Calculator
package.name = mycalculator
package.domain = org.diptarafder

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,ttf,txt

version = 1.0.0

requirements = python3,kivy

orientation = portrait

fullscreen = 0

android.archs = arm64-v8a, armeabi-v7a

android.minapi = 21
android.api = 35

android.accept_sdk_license = True

icon.filename = %(source.dir)s/assets/icon.png

presplash.filename = %(source.dir)s/assets/presplash.png


[buildozer]

log_level = 2
warn_on_root = 1
