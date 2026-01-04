import os
import sys

from pedalboard import Pedalboard, Chorus, Reverb, Distortion
from pedalboard.io import AudioStream


def get_resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    base_path = getattr(sys, '_MEIPASS', os.path.dirname(
        os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)

# Example usage:
# plugin_path = get_resource_path("assets/my_plugin.vst3")


# 1. Define your effect chain
board = Pedalboard([
    Distortion(drive_db=20),
    Chorus(),
    Reverb(room_size=0.5)
])

# 2. Open a live audio stream
# Tip: Use AudioStream.default_input_device_name to find your interface name
with AudioStream(
    input_device_name="Your Interface Name",  # e.g., "Focusrite USB"
    output_device_name="Your Speakers/Headphones"
) as stream:
    # 3. Assign the pedalboard to the stream
    stream.plugins = board

    input("Press Enter to stop the live processing...")
