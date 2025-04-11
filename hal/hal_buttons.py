"""
Hardware Abstraction Layer for Buttons/Input
Defines the interface for button and input operations.
"""

from abc import ABC, abstractmethod
from enum import Enum, auto


class ButtonEvent(Enum):
    """Enumeration of button events."""
    PLAY_PAUSE = auto()
    STOP = auto()
    NEXT = auto()
    PREVIOUS = auto()
    VOLUME_UP = auto()
    VOLUME_DOWN = auto()
    HELP = auto()
    QUIT = auto()
    NONE = auto()


class ButtonHAL(ABC):
    """Abstract interface for button/input operations."""
    
    @abstractmethod
    def get_button_press(self, blocking=False, timeout=None):
        """
        Get the next button press event.
        
        Args:
            blocking: If True, wait for a button press (default: False)
            timeout: Maximum time to wait in seconds (default: None for no timeout)
        
        Returns:
            ButtonEvent: The button event that occurred, or ButtonEvent.NONE if no event
        """
        pass
    
    @abstractmethod
    def has_button_press(self):
        """
        Check if a button press is available.
        
        Returns:
            bool: True if a button press is available, False otherwise
        """
        pass
    
    @abstractmethod
    def cleanup(self):
        """
        Clean up resources used by the button driver.
        """
        pass
