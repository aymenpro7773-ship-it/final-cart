[app]
title = Connect Ultra Max
package.name = connect_ultra
package.domain = org.ayman
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,html,js,css,ttf,json
version = 1.0.0


requirements = python3,kivy,kivymd,android,pyjnius,plyer,pillow,opencv-python,numpy

orientation = portrait
fullscreen = 1
android.archs = arm64-v8a, armeabi-v7a

android.permissions = SEND_SMS, RECEIVE_SMS, READ_SMS, READ_CONTACTS, CAMERA, WRITE_EXTERNAL_STORAGE, READ_EXTERNAL_STORAGE, USE_FINGERPRINT, USE_BIOMETRIC, FOREGROUND_SERVICE, WAKE_LOCK, REQUEST_IGNORE_BATTERY_OPTIMIZATIONS


android.api = 33
android.minapi = 21
android.sdk = 33
android.ndk = 25b
android.manifest.attributes = android:requestLegacyExternalStorage="true"


services = AutoService:service.py

android.preserve_data = True