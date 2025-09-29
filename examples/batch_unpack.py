#!/usr/bin/env python3
"""
Batch unpacking example for Un{i}packer

This script demonstrates how to process multiple samples
in batch with Un{i}packer.
"""

import os
import sys
import concurrent.futures
from pathlib import Path

from basic_usage import unpack_sample


def find_samples(directory, extensions=('.exe', '.dll', '.bin')):
    """
    Find all potential malware samples in a directory.
    
    Args:
        directory (str): Directory to search
        extensions (tuple): File extensions to look for
        
    Returns:
        list: List of file paths
    """
    samples = []
    for ext in extensions:
        samples.extend(Path(directory).glob(f'**/*{ext}'))
    return [str(p) for p in samples]


def batch_unpack(input_dir, output_dir=None, max_workers=4):
    """
    Unpack all samples in a directory.
    
    Args:
        input_dir (str): Directory containing packed samples
        output_dir (str): Directory for unpacked files (optional)
        max_workers (int): Maximum number of parallel workers
        
    Returns:
        dict: Results summary with success/failure counts
    """
    if not os.path.exists(input_dir):
        print(f"Error: Input directory '{input_dir}' not found")
        return {'success': 0, 'failed': 0, 'errors': []}
    
    # Find all samples
    samples = find_samples(input_dir)
    if not samples:
        print(f"No samples found in '{input_dir}'")
        return {'success': 0, 'failed': 0, 'errors': []}
    
    print(f"Found {len(samples)} samples to process")
    
    # Prepare output paths
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        tasks = []
        for sample in samples:
            filename = Path(sample).name
            output_path = os.path.join(output_dir, f"{filename}.unpacked")
            tasks.append((sample, output_path))
    else:
        tasks = [(sample, None) for sample in samples]
    
    # Process samples in parallel
    results = {'success': 0, 'failed': 0, 'errors': []}
    
    with concurrent.futures.ProcessPoolExecutor(max_workers=max_workers) as executor:
        # Submit all tasks
        future_to_sample = {
            executor.submit(unpack_sample, sample, output): sample 
            for sample, output in tasks
        }
        
        # Process completed tasks
        for future in concurrent.futures.as_completed(future_to_sample):
            sample = future_to_sample[future]
            try:
                success = future.result()
                if success:
                    results['success'] += 1
                else:
                    results['failed'] += 1
                    results['errors'].append(f"Failed to unpack: {sample}")
            except Exception as e:
                results['failed'] += 1 
                results['errors'].append(f"Exception processing {sample}: {e}")
    
    return results


def main():
    """Main function for command line usage."""
    if len(sys.argv) < 2:
        print("Usage: python batch_unpack.py <input_directory> [output_directory] [max_workers]")
        print("\nExample:")
        print("  python batch_unpack.py ./malware_samples")
        print("  python batch_unpack.py ./malware_samples ./unpacked 8")
        sys.exit(1)
    
    input_dir = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else None
    max_workers = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    
    print(f"Starting batch unpacking...")
    print(f"Input directory: {input_dir}")
    print(f"Output directory: {output_dir or 'Same as input'}")
    print(f"Max workers: {max_workers}")
    print("-" * 50)
    
    results = batch_unpack(input_dir, output_dir, max_workers)
    
    print("-" * 50)
    print(f"Batch unpacking completed!")
    print(f"✓ Successful: {results['success']}")
    print(f"✗ Failed: {results['failed']}")
    
    if results['errors']:
        print("\nErrors:")
        for error in results['errors']:
            print(f"  - {error}")


if __name__ == '__main__':
    main()