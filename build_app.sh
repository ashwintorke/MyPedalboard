#!/bin/bash

# 1. Clean up old builds
echo "Cleaning old build files..."
rm -rf build dist

# 2. Run PyInstaller
echo "Bundling Python code..."
pyinstaller -w --onefile --name="MyPedalboard" --collect-all "pedalboard" src/gui.py

# 3. Inject Permissions into Info.plist
echo "Injecting Microphone and Camera permissions..."
/usr/libexec/PlistBuddy -c "Add :NSMicrophoneUsageDescription string 'Guitar processing access.'" dist/MyPedalboard.app/Contents/Info.plist
/usr/libexec/PlistBuddy -c "Add :NSCameraUsageDescription string 'Continuity Microphone access.'" dist/MyPedalboard.app/Contents/Info.plist

# 4. Apply Entitlements and Sign
echo "Applying Entitlements and signing app..."
codesign --force --deep --sign - --entitlements entitlements.plist dist/MyPedalboard.app

echo "SUCCESS! Your app is ready in the dist/ folder."