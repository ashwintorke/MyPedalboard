# engine.py
from pedalboard import Pedalboard, Chorus, Reverb, Distortion, Gain
from pedalboard.io import AudioStream


class PedalboardEngine:
    def __init__(self):
        # The Rack: Defined once when the app opens
        self.board = Pedalboard([
            Gain(gain_db=0),        # Index 0: Master Gain
            Distortion(drive_db=20),  # Index 1: Distortion
            Chorus(),               # Index 2: Chorus
            Reverb(room_size=0.5)   # Index 3: Reverb
        ])

    def set_gain(self, new_db):
        """Adjusts the first plugin in the rack."""
        self.board[0].gain_db = new_db

    def set_reverb(self, room_size):
        """Adjusts the fourth plugin in the rack."""
        self.board[3].room_size = room_size

    def get_devices(self):
        """Returns lists of hardware found on your Mac."""
        return AudioStream.input_device_names, AudioStream.output_device_names

    def run(self, input_device, output_device):
        """The Live Stream connector (Context Manager)."""
        return AudioStream(
            input_device,
            output_device,
            allow_feedback=True,
            plugins=self.board
        )
