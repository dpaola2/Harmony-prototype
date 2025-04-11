"""
Software Audio Driver
Implements the AudioHAL interface using Python audio libraries.
"""

import os
import time
import threading
import pygame
from hal.hal_audio import AudioHAL


class AudioDriverSoftware(AudioHAL):
    """Software implementation of the AudioHAL interface using pygame."""
    
    def __init__(self):
        """Initialize the audio driver."""
        pygame.mixer.init()
        self._current_file = None
        self._playing = False
        self._volume = 0.5
        pygame.mixer.music.set_volume(self._volume)
        
        # For tracking playback position
        self._start_time = 0
        self._pause_time = 0
        self._paused_position = 0
        self._duration = 0
        
    def play(self, file_path):
        """
        Start playing audio from the specified file.
        
        Args:
            file_path: Path to the audio file to play
            
        Returns:
            bool: True if playback started successfully, False otherwise
        """
        try:
            if not os.path.exists(file_path):
                return False
                
            pygame.mixer.music.load(file_path)
            pygame.mixer.music.play()
            
            self._current_file = file_path
            self._playing = True
            self._start_time = time.time()
            self._paused_position = 0
            
            # Try to get duration (may not work for all formats)
            try:
                sound = pygame.mixer.Sound(file_path)
                self._duration = sound.get_length()
            except:
                self._duration = 0
                
            return True
        except Exception as e:
            print(f"Error playing audio: {e}")
            return False
    
    def pause(self):
        """
        Pause the currently playing audio.
        
        Returns:
            bool: True if paused successfully, False otherwise
        """
        if self._playing and not pygame.mixer.music.get_busy():
            return False
            
        pygame.mixer.music.pause()
        self._playing = False
        self._pause_time = time.time()
        self._paused_position = self.get_position()
        return True
    
    def resume(self):
        """
        Resume playback of paused audio.
        
        Returns:
            bool: True if resumed successfully, False otherwise
        """
        if self._playing:
            return False
            
        pygame.mixer.music.unpause()
        self._playing = True
        self._start_time = time.time() - self._paused_position
        return True
    
    def stop(self):
        """
        Stop the currently playing audio.
        
        Returns:
            bool: True if stopped successfully, False otherwise
        """
        pygame.mixer.music.stop()
        self._playing = False
        self._current_file = None
        self._paused_position = 0
        return True
    
    def set_volume(self, volume):
        """
        Set the playback volume.
        
        Args:
            volume: Volume level (0.0 to 1.0)
            
        Returns:
            bool: True if volume was set successfully, False otherwise
        """
        if volume < 0.0 or volume > 1.0:
            return False
            
        self._volume = volume
        pygame.mixer.music.set_volume(volume)
        return True
    
    def is_playing(self):
        """
        Check if audio is currently playing.
        
        Returns:
            bool: True if audio is playing, False otherwise
        """
        return self._playing and pygame.mixer.music.get_busy()
    
    def get_position(self):
        """
        Get the current playback position in seconds.
        
        Returns:
            float: Current position in seconds
        """
        if not self._current_file:
            return 0.0
            
        if self._playing:
            return time.time() - self._start_time
        else:
            return self._paused_position
    
    def get_duration(self):
        """
        Get the total duration of the current track in seconds.
        
        Returns:
            float: Duration in seconds
        """
        return self._duration
    
    def cleanup(self):
        """Clean up resources used by the audio driver."""
        pygame.mixer.quit()
