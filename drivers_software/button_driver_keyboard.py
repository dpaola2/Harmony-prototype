"""
Software Button Driver
Implements the ButtonHAL interface using keyboard input.
"""

import sys
import select
import termios
import tty
import threading
from hal.hal_buttons import ButtonHAL, ButtonEvent


class ButtonDriverKeyboard(ButtonHAL):
    """Software implementation of the ButtonHAL interface using keyboard input."""
    
    def __init__(self):
        """Initialize the button driver."""
        self._running = True
        self._button_queue = []
        self._lock = threading.Lock()
        
        # Start a thread to read keyboard input
        self._input_thread = threading.Thread(target=self._read_input)
        self._input_thread.daemon = True
        self._input_thread.start()
    
    def _read_input(self):
        """Read keyboard input in a separate thread."""
        # Save terminal settings
        old_settings = termios.tcgetattr(sys.stdin)
        try:
            # Set terminal to raw mode
            tty.setraw(sys.stdin.fileno())
            
            while self._running:
                # Check if input is available
                if select.select([sys.stdin], [], [], 0.1)[0]:
                    key = sys.stdin.read(1)
                    
                    # Map keys to button events
                    event = None
                    if key == ' ':
                        event = ButtonEvent.PLAY_PAUSE
                    elif key.lower() == 's':
                        event = ButtonEvent.STOP
                    elif key.lower() == 'n':
                        event = ButtonEvent.NEXT
                    elif key.lower() == 'p':
                        event = ButtonEvent.PREVIOUS
                    elif key in ['+', '=']:
                        event = ButtonEvent.VOLUME_UP
                    elif key in ['-', '_']:
                        event = ButtonEvent.VOLUME_DOWN
                    elif key.lower() == 'h':
                        event = ButtonEvent.HELP
                    elif key.lower() == 'q':
                        event = ButtonEvent.QUIT
                    
                    # Add event to queue if valid
                    if event is not None:
                        with self._lock:
                            self._button_queue.append(event)
        finally:
            # Restore terminal settings
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)
    
    def get_button_press(self, blocking=False, timeout=None):
        """
        Get the next button press event.
        
        Args:
            blocking: If True, wait for a button press (default: False)
            timeout: Maximum time to wait in seconds (default: None for no timeout)
            
        Returns:
            ButtonEvent: The button event that occurred, or ButtonEvent.NONE if no event
        """
        if not blocking:
            with self._lock:
                if self._button_queue:
                    return self._button_queue.pop(0)
                return ButtonEvent.NONE
        
        # Blocking mode
        start_time = threading.time.time()
        while True:
            with self._lock:
                if self._button_queue:
                    return self._button_queue.pop(0)
            
            # Check timeout
            if timeout is not None:
                if threading.time.time() - start_time > timeout:
                    return ButtonEvent.NONE
            
            # Sleep briefly to avoid busy waiting
            threading.time.sleep(0.1)
    
    def has_button_press(self):
        """
        Check if a button press is available.
        
        Returns:
            bool: True if a button press is available, False otherwise
        """
        with self._lock:
            return len(self._button_queue) > 0
    
    def cleanup(self):
        """Clean up resources used by the button driver."""
        self._running = False
        if self._input_thread.is_alive():
            self._input_thread.join(1.0)
