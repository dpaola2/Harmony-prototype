"""
Hardware Abstraction Layer for Storage
Defines the interface for file storage and access.
"""

from abc import ABC, abstractmethod


class StorageHAL(ABC):
    """Abstract interface for storage operations."""
    
    @abstractmethod
    def list_files(self, directory=None, extension=None):
        """
        List files in the specified directory with the given extension.
        
        Args:
            directory: Directory to list files from (default: None for root/current)
            extension: File extension to filter by (default: None for all files)
        
        Returns:
            list: List of file paths
        """
        pass
    
    @abstractmethod
    def file_exists(self, file_path):
        """
        Check if a file exists.
        
        Args:
            file_path: Path to the file to check
        
        Returns:
            bool: True if the file exists, False otherwise
        """
        pass
    
    @abstractmethod
    def get_file_size(self, file_path):
        """
        Get the size of a file in bytes.
        
        Args:
            file_path: Path to the file
        
        Returns:
            int: Size of the file in bytes
        """
        pass
    
    @abstractmethod
    def read_file(self, file_path):
        """
        Read the entire contents of a file.
        
        Args:
            file_path: Path to the file to read
        
        Returns:
            bytes: File contents
        """
        pass
    
    @abstractmethod
    def open_file(self, file_path, mode='rb'):
        """
        Open a file and return a file handle.
        
        Args:
            file_path: Path to the file to open
            mode: File open mode (default: 'rb')
        
        Returns:
            file: File handle
        """
        pass
    
    @abstractmethod
    def close_file(self, file_handle):
        """
        Close a file handle.
        
        Args:
            file_handle: File handle to close
        """
        pass
