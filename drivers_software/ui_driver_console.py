"""
Software UI Driver
Implements the UIHAL interface using console/terminal output.
"""

import os
import sys
from hal.hal_ui import UIHAL


class UIDriverConsole(UIHAL):
    """Software implementation of the UIHAL interface using console output."""
    
    def __init__(self):
        """Initialize the UI driver."""
        self._last_track_info = None
    
    def display_message(self, message):
        """
        Display a message to the user.
        
        Args:
            message: Message to display
        """
        print(f"\n{message}")
    
    def display_error(self, error):
        """
        Display an error message to the user.
        
        Args:
            error: Error message to display
        """
        print(f"\nERROR: {error}", file=sys.stderr)
    
    def display_track_info(self, track_name, current_time=None, total_time=None):
        """
        Display information about the current track.
        
        Args:
            track_name: Name of the current track
            current_time: Current playback time in seconds (optional)
            total_time: Total track duration in seconds (optional)
        """
        # Format the track name (extract just the filename)
        track_display = os.path.basename(track_name)
        
        # Format time display if available
        time_display = ""
        if current_time is not None:
            mins_current = int(current_time) // 60
            secs_current = int(current_time) % 60
            
            if total_time is not None:
                mins_total = int(total_time) // 60
                secs_total = int(total_time) % 60
                time_display = f" [{mins_current:02d}:{secs_current:02d}/{mins_total:02d}:{secs_total:02d}]"
            else:
                time_display = f" [{mins_current:02d}:{secs_current:02d}]"
        
        # Only update display if information has changed
        track_info = f"Now Playing: {track_display}{time_display}"
        if track_info != self._last_track_info:
            print(f"\r{track_info}", end="")
            sys.stdout.flush()
            self._last_track_info = track_info
    
    def display_volume(self, volume):
        """
        Display the current volume level.
        
        Args:
            volume: Current volume level (0.0 to 1.0)
        """
        volume_percent = int(volume * 100)
        volume_bars = int(volume * 10)
        bar_display = "█" * volume_bars + "░" * (10 - volume_bars)
        print(f"\nVolume: {volume_percent}% [{bar_display}]")
    
    def display_help(self):
        """Display help information to the user."""
        help_text = """
MP3 Player Controls:
-------------------
Space       - Play/Pause
s           - Stop
n           - Next track
p           - Previous track
+ or =      - Volume up
- or _      - Volume down
h           - Show this help
q           - Quit
"""
        print(help_text)
    
    def clear_display(self):
        """Clear the display."""
        # For console, we'll just print some newlines
        print("\n" * 2)
