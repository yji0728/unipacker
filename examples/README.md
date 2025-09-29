# Un{i}packer Examples

This directory contains example scripts that demonstrate how to use Un{i}packer programmatically.

## Examples

### basic_usage.py
Demonstrates basic programmatic usage of Un{i}packer to unpack a single malware sample.

**Usage:**
```bash
python basic_usage.py sample.exe
python basic_usage.py sample.exe unpacked_sample.exe
```

**Features:**
- Simple function to unpack a single sample
- Error handling and progress feedback
- Configurable output path

### batch_unpack.py
Shows how to process multiple samples in batch using parallel processing.

**Usage:**
```bash
python batch_unpack.py ./malware_samples
python batch_unpack.py ./malware_samples ./unpacked_output
python batch_unpack.py ./malware_samples ./unpacked_output 8
```

**Features:**
- Automatic sample discovery in directories
- Parallel processing for efficiency
- Progress reporting and error summary
- Configurable worker count

## Getting Started

1. **Install Un{i}packer:**
   ```bash
   pip install unipacker
   ```

2. **Run a basic example:**
   ```bash
   cd examples
   python basic_usage.py /path/to/packed_malware.exe
   ```

3. **Process multiple samples:**
   ```bash
   python batch_unpack.py /path/to/sample_directory
   ```

## Integration Tips

- These scripts can be integrated into larger malware analysis pipelines
- Use the `unpack_sample()` function from `basic_usage.py` as a building block
- Consider adding logging for production use
- Add hash verification and metadata extraction as needed

## Error Handling

All examples include basic error handling:
- File existence checks
- Exception catching and reporting
- Graceful failure modes

For production use, consider adding:
- Detailed logging
- Timeout handling
- Resource cleanup
- Progress persistence