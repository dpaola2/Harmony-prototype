"""
MP3 Player Application
Core playback logic and track management.
"""

import os
import time
import threading
from hal.hal_buttons import ButtonEvent


class MP3Player:
    """MP3 Player application class."""
    
    def __init__(self, audio_hal, storage_hal, ui_hal, button_hal):
        """
        Initialize the MP3 Player.
        
        Args:
            audio_hal: Audio HAL implementation
            storage_hal: Storage HAL implementation
            ui_hal: UI HAL implementation
            button_hal: Button HAL implementation
        """
        self._audio = audio_hal
        self._storage = storage_hal
        self._ui = ui_hal
        self._buttons = button_hal
        
        self._running = False
        self._track_list = []
        self._current_track_index = -1
        self._volume = 0.5
        
        # Set initial volume
        self._audio.set_volume(self._volume)
        
        # UI update thread
        self._ui_thread = None
    
    def _load_track_list(self):
        """Load the list of MP3 files from storage."""
        self._track_list = self._storage.list_files(extension=".mp3")
        
        if not self._track_list:
            self._ui.display_error("No MP3 files found in the current directory")
            return False
        
        self._ui.display_message(f"Found {len(self._track_list)} MP3 files")
        return True
    
    def _play_current_track(self):
        """Play the current track."""
        if not self._track_list or self._current_track_index < 0:
            return False
        
        track_path = self._track_list[self._current_track_index]
        if not self._storage.file_exists(track_path):
            self._ui.display_error(f"File not found: {track_path}")
            return False
        
        if self._audio.play(track_path):
            self._ui.display_track_info(track_path)
            return True
        else:
            self._ui.display_error(f"Failed to play: {track_path}")
            return False
    
    def _next_track(self):
        """Switch to the next track."""
        if not self._track_list:
            return False
        
        self._current_track_index = (self._current_track_index + 1) % len(self._track_list)
        return self._play_current_track()
    
    def _previous_track(self):
        """Switch to the previous track."""
        if not self._track_list:
            return False
        
        self._current_track_index = (self._current_track_index - 1) % len(self._track_list)
        return self._play_current_track()
    
    def _increase_volume(self):
        """Increase the volume."""
        self._volume = min(1.0, self._volume + 0.1)
        self._audio.set_volume(self._volume)
        self._ui.display_volume(self._volume)
    
    def _decrease_volume(self):
        """Decrease the volume."""
        self._volume = max(0.0, self._volume - 0.1)
        self._audio.set_volume(self._volume)
        self._ui.display_volume(self._volume)
    
    def _update_ui(self):
        """Update the UI with current playback information."""
        while self._running:
            if self._audio.is_playing():
                current_track = self._track_list[self._current_track_index]
                position = self._audio.get_position()
                duration = self._audio.get_duration()
                self._ui.display_track_info(current_track, position, duration)
            
            time.sleep(0.5)
    
    def run(self):
        """Run the MP3 Player application."""
        self._running = True
        
        # Load track list
        if not self._load_track_list():
            self._running = False
            return
        
        # Start with the first track
        self._current_track_index = 0
        self._play_current_track()
        
        # Start UI update thread
        self._ui_thread = threading.Thread(target=self._update_ui)
        self._ui_thread.daemon = True
        self._ui_thread.start()
        
        # Main event loop
        while self._running:
            # Process button events
            event = self._buttons.get_button_press(blocking=True, timeout=0.1)
            
            if event == ButtonEvent.PLAY_PAUSE:
                if self._audio.is_playing():
                    self._audio.pause()
                    self._ui.display_message("Paused")
                else:
                    self._audio.resume()
                    self._ui.display_message("Resumed")
            
            elif event == ButtonEvent.STOP:
                self._audio.stop()
                self._ui.display_message("Stopped")
            
            elif event == ButtonEvent.NEXT:
                self._next_track()
                self._ui.display_message("Next track")
            
            elif event == ButtonEvent.PREVIOUS:
                self._previous_track()
                self._ui.display_message("Previous track")
            
            elif event == ButtonEvent.VOLUME_UP:
                self._increase_volume()
            
            elif event == ButtonEvent.VOLUME_DOWN:
                self._decrease_volume()
            
            elif event == ButtonEvent.HELP:
                self._ui.display_help()
            
            elif event == ButtonEvent.QUIT:
                self._ui.display_message("Quitting...")
                self._running = False
            
            # Check if current track has finished
            if not self._audio.is_playing() and self._current_track_index >= 0:
                # Auto-advance to next track
                self._next_track()
    
    def cleanup(self):
        """Clean up resources used by the MP3 Player."""
        self._running = False
        
        if self._ui_thread and self._ui_thread.is_alive():
            self._ui_thread.join(1.0)
        
        self._audio.stop()
        self._audio.cleanup()
        self._buttons.cleanup()
