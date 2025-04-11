"""
Hardware Abstraction Layer for User Interface
Defines the interface for user interface operations.
"""

from abc import ABC, abstractmethod


class UIHAL(ABC):
    """Abstract interface for user interface operations."""
    
    @abstractmethod
    def display_message(self, message):
        """
        Display a message to the user.
        
        Args:
            message: Message to display
        """
        pass
    
    @abstractmethod
    def display_error(self, error):
        """
        Display an error message to the user.
        
        Args:
            error: Error message to display
        """
        pass
    
    @abstractmethod
    def display_track_info(self, track_name, current_time=None, total_time=None):
        """
        Display information about the current track.
        
        Args:
            track_name: Name of the current track
            current_time: Current playback time in seconds (optional)
            total_time: Total track duration in seconds (optional)
        """
        pass
    
    @abstractmethod
    def display_volume(self, volume):
        """
        Display the current volume level.
        
        Args:
            volume: Current volume level (0.0 to 1.0)
        """
        pass
    
    @abstractmethod
    def display_help(self):
        """
        Display help information to the user.
        """
        pass
    
    @abstractmethod
    def clear_display(self):
        """
        Clear the display.
        """
        pass
