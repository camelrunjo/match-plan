#!/bin/bash
# Runs on an emulator in the build: installs the app, opens it, walks through a plan, and keeps pictures and the crash log.
set -x; mkdir -p shots; A=app/build/outputs/apk/debug/app-debug.apk
adb shell settings put global hide_error_dialogs 1; adb install -r $A; adb logcat -c; adb shell am start -W -n com.khutta.matchplan/.MainActivity; sleep 25; python3 smoke.py calm
adb exec-out screencap -p > shots/1-home.png
python3 smoke.py > shots/walk.txt 2>&1 || true
adb shell svc wifi disable; adb shell svc data disable; adb shell am force-stop com.khutta.matchplan; adb shell am start -W -n com.khutta.matchplan/.MainActivity; sleep 12; python3 smoke.py calm; adb exec-out screencap -p > shots/8-offline.png
adb shell cmd locale set-app-locales com.khutta.matchplan --user 0 --locales ar; adb shell pm clear com.khutta.matchplan; adb shell cmd locale set-app-locales com.khutta.matchplan --user 0 --locales ar-JO
adb shell am start -W -n com.khutta.matchplan/.MainActivity; sleep 12; python3 smoke.py ar >> shots/walk.txt 2>&1 || true
adb logcat -d -s AndroidRuntime:E chromium:I > shots/log.txt; cat shots/walk.txt; ! grep -q "Process: com.khutta" shots/log.txt
