"""
Software Storage Driver
Implements the StorageHAL interface using Python's file I/O.
"""

import os
from hal.hal_storage import StorageHAL


class StorageDriverSoftware(StorageHAL):
    """Software implementation of the StorageHAL interface using Python's file I/O."""
    
    def list_files(self, directory=None, extension=None):
        """
        List files in the specified directory with the given extension.
        
        Args:
            directory: Directory to list files from (default: None for current)
            extension: File extension to filter by (default: None for all files)
            
        Returns:
            list: List of file paths
        """
        if directory is None:
            directory = os.getcwd()
            
        try:
            files = []
            for file in os.listdir(directory):
                file_path = os.path.join(directory, file)
                if os.path.isfile(file_path):
                    if extension is None or file.lower().endswith(extension.lower()):
                        files.append(file_path)
            return files
        except Exception as e:
            print(f"Error listing files: {e}")
            return []
    
    def file_exists(self, file_path):
        """
        Check if a file exists.
        
        Args:
            file_path: Path to the file to check
            
        Returns:
            bool: True if the file exists, False otherwise
        """
        return os.path.isfile(file_path)
    
    def get_file_size(self, file_path):
        """
        Get the size of a file in bytes.
        
        Args:
            file_path: Path to the file
            
        Returns:
            int: Size of the file in bytes
        """
        if not self.file_exists(file_path):
            return 0
        return os.path.getsize(file_path)
    
    def read_file(self, file_path):
        """
        Read the entire contents of a file.
        
        Args:
            file_path: Path to the file to read
            
        Returns:
            bytes: File contents
        """
        try:
            with open(file_path, 'rb') as f:
                return f.read()
        except Exception as e:
            print(f"Error reading file: {e}")
            return b''
    
    def open_file(self, file_path, mode='rb'):
        """
        Open a file and return a file handle.
        
        Args:
            file_path: Path to the file to open
            mode: File open mode (default: 'rb')
            
        Returns:
            file: File handle
        """
        try:
            return open(file_path, mode)
        except Exception as e:
            print(f"Error opening file: {e}")
            return None
    
    def close_file(self, file_handle):
        """
        Close a file handle.
        
        Args:
            file_handle: File handle to close
        """
        if file_handle:
            file_handle.close()
