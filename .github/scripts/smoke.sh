#!/bin/bash
# 製品版設定のAPKを入れて起動し、落ちないか確認する
set -u
PKG=io.github.fullmoonsatoshi.geigercounter
APK=$(ls android/app/build/outputs/apk/release/*.apk | head -1)
adb install -r -g "$APK"
adb logcat -c
adb shell monkey -p $PKG -c android.intent.category.LAUNCHER 1
sleep 25
adb logcat -d > logcat.txt
echo "----- クラッシュ記録 -----"
grep -n -A40 "FATAL EXCEPTION" logcat.txt | head -120 || true
if adb shell pidof $PKG >/dev/null && ! grep -q "FATAL EXCEPTION" logcat.txt; then
  echo "OK: 起動後も動いています"
  adb shell dumpsys activity activities | grep -m3 "$PKG" || true
else
  echo "NG: アプリが落ちました"
  exit 1
fi
