#!/usr/bin/env python3
"""
MP3 Player - Mark 1
Entry point for the MP3 Player application.
Sets up the system and runs the main loop.
"""

import os
import sys
from hal.hal_audio import AudioHAL
from hal.hal_storage import StorageHAL
from hal.hal_ui import UIHAL
from hal.hal_buttons import ButtonHAL
from drivers_software.audio_driver_software import AudioDriverSoftware
from drivers_software.storage_driver_software import StorageDriverSoftware
from drivers_software.ui_driver_console import UIDriverConsole
from drivers_software.button_driver_keyboard import ButtonDriverKeyboard
from application.mp3_player import MP3Player


def main():
    """Initialize the MP3 Player and run the main loop."""
    # Initialize HAL drivers
    audio_driver = AudioDriverSoftware()
    storage_driver = StorageDriverSoftware()
    ui_driver = UIDriverConsole()
    button_driver = ButtonDriverKeyboard()
    
    # Create MP3 Player application
    player = MP3Player(audio_driver, storage_driver, ui_driver, button_driver)
    
    # Start the application
    try:
        ui_driver.display_message("MP3 Player - Mark 1")
        ui_driver.display_message("Press 'h' for help")
        player.run()
    except KeyboardInterrupt:
        ui_driver.display_message("Exiting MP3 Player...")
    finally:
        # Clean up resources
        player.cleanup()


if __name__ == "__main__":
    main()
