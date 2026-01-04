# MyPedalboard

This project is a real-time audio processing application built using Python. It utilizes the Spotify pedalboard library for high-quality audio effects and tkinter for a graphical user interface. The application is designed to be bundled as a native macOS .app with full support for system permissions and hardware entitlements.

---

## Project Structure

* **src/engine.py**: The audio processing core. It defines the plugin chain (Gain, Distortion, Chorus, Reverb) and manages the audio stream.
* **src/gui.py**: The interface layer. It handles hardware device selection, user input via sliders, and manages the threading required to keep the UI responsive.
* **entitlements.plist**: A macOS security file that grants the application permission to access audio hardware and wireless continuity devices.
* **build_app.sh**: An automation script to compile the Python code into a standalone macOS .app bundle.

---

## Technical Specifications

### Audio Engine
The engine utilizes a context-managed AudioStream to minimize latency. The plugin chain is indexed for real-time parameter updates:
* **Slot 0**: Gain (Master Volume)
* **Slot 1**: Distortion (Drive)
* **Slot 2**: Chorus
* **Slot 3**: Reverb (Room Size)

### GUI and Threading
To prevent the macOS "spinning wheel" (Application Not Responding), the audio processing is moved to a background daemon thread. The GUI communicates parameter changes to the engine via lambda functions, ensuring that slider movements are reflected in the audio processing loop without interrupting the signal flow.

---

## Installation and Setup

### Prerequisites
* Python 3.12 or higher (3.14 recommended)
* Virtual Environment (venv)

### Environment Configuration
1. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install pedalboard tkinter pyinstaller
   ```

---

## Building the Application

To create a standalone macOS application that includes the necessary privacy permissions and hardware entitlements, follow these steps:

1. Ensure the entitlements.plist file is in the root directory.
2. Grant execution permissions to the build script:
   ```bash
   chmod +x build_app.sh
   ```
3. Execute the build:
   ```bash
   ./build_app.sh
   ```

The finalized application will be located in the dist/ directory as MyPedalboard.app.

---

## Security and Permissions

On macOS, the application requires explicit authorization to access audio inputs.

1. Upon the first launch, the system will prompt for Microphone access.
2. If the prompt does not appear, navigate to System Settings > Privacy & Security > Microphone and manually enable the application.
3. For wireless iPhone (Continuity) microphone support, ensure both Bluetooth and WiFi are enabled, and the entitlements.plist has been applied during the code-signing process.

---

## Usage

1. Launch the application.
2. Select the desired Input Device (e.g., Audio Interface, iPhone, or Built-in Mic).
3. Select the Output Device (e.g., Headphones or External Speakers).
4. Click Power On Engine to begin processing.
5. Adjust the Master Gain and Reverb sliders to modify the sound in real-time.

**Note**: It is highly recommended to use headphones to prevent feedback loops when using high-gain settings or built-in microphones.