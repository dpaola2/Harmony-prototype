"""
Hardware Abstraction Layer for Audio
Defines the interface for audio playback functionality.
"""

from abc import ABC, abstractmethod


class AudioHAL(ABC):
    """Abstract interface for audio playback."""
    
    @abstractmethod
    def play(self, file_path):
        """
        Start playing audio from the specified file.
        
        Args:
            file_path: Path to the audio file to play
        
        Returns:
            bool: True if playback started successfully, False otherwise
        """
        pass
    
    @abstractmethod
    def pause(self):
        """
        Pause the currently playing audio.
        
        Returns:
            bool: True if paused successfully, False otherwise
        """
        pass
    
    @abstractmethod
    def resume(self):
        """
        Resume playback of paused audio.
        
        Returns:
            bool: True if resumed successfully, False otherwise
        """
        pass
    
    @abstractmethod
    def stop(self):
        """
        Stop the currently playing audio.
        
        Returns:
            bool: True if stopped successfully, False otherwise
        """
        pass
    
    @abstractmethod
    def set_volume(self, volume):
        """
        Set the playback volume.
        
        Args:
            volume: Volume level (0.0 to 1.0)
        
        Returns:
            bool: True if volume was set successfully, False otherwise
        """
        pass
    
    @abstractmethod
    def is_playing(self):
        """
        Check if audio is currently playing.
        
        Returns:
            bool: True if audio is playing, False otherwise
        """
        pass
    
    @abstractmethod
    def get_position(self):
        """
        Get the current playback position in seconds.
        
        Returns:
            float: Current position in seconds
        """
        pass
    
    @abstractmethod
    def get_duration(self):
        """
        Get the total duration of the current track in seconds.
        
        Returns:
            float: Duration in seconds
        """
        pass
    
    @abstractmethod
    def cleanup(self):
        """
        Clean up resources used by the audio driver.
        """
        pass
