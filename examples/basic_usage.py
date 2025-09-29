#!/usr/bin/env python3
"""
Basic Un{i}packer usage example

This script demonstrates how to use Un{i}packer programmatically
to unpack malware samples.
"""

import os
import sys
import threading
from pathlib import Path

from unipacker.core import Sample, SimpleClient, UnpackerEngine
from unipacker.utils import RepeatedTimer


def unpack_sample(sample_path, output_path=None):
    """
    Unpack a single malware sample.
    
    Args:
        sample_path (str): Path to the packed malware sample
        output_path (str): Path where unpacked file should be saved
                          (defaults to sample_path with .unpacked extension)
    
    Returns:
        bool: True if unpacking was successful, False otherwise
    """
    if not os.path.exists(sample_path):
        print(f"Error: Sample file '{sample_path}' not found")
        return False
    
    if output_path is None:
        output_path = str(Path(sample_path).with_suffix('.unpacked.exe'))
    
    try:
        # Create sample object
        sample = Sample(sample_path)
        
        # Set up unpacker with output path
        event = threading.Event()
        client = SimpleClient(event)
        
        # Optional: Set up heartbeat for long-running unpacking
        heartbeat = RepeatedTimer(30, print, f"- Still unpacking {sample_path} -")
        
        # Create unpacker engine
        engine = UnpackerEngine(sample, output_path)
        engine.register_client(client)
        
        print(f"Starting unpacking of: {sample_path}")
        print(f"Output will be saved to: {output_path}")
        
        # Start heartbeat and unpacking
        heartbeat.start()
        threading.Thread(target=engine.emu).start()
        
        # Wait for completion
        event.wait()
        
        # Clean up
        heartbeat.stop() 
        engine.stop()
        
        # Check if unpacking was successful
        if os.path.exists(output_path):
            print(f"✓ Unpacking successful: {output_path}")
            return True
        else:
            print(f"✗ Unpacking failed - no output file generated")
            return False
            
    except Exception as e:
        print(f"✗ Error during unpacking: {e}")
        return False


def main():
    """Main function for command line usage."""
    if len(sys.argv) < 2:
        print("Usage: python basic_usage.py <sample_path> [output_path]")
        print("\nExample:")
        print("  python basic_usage.py malware.exe")
        print("  python basic_usage.py malware.exe unpacked_malware.exe")
        sys.exit(1)
    
    sample_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    
    success = unpack_sample(sample_path, output_path)
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()