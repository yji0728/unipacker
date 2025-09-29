     _   _         __  _  __                    _
    | | | |       / / (_) \ \                  | |
    | | | |_ __  | |   _   | | _ __   __ _  ___| | _____ _ __
    | | | | '_ \/ /   | |   \ \ '_ \ / _` |/ __| |/ / _ \ '__|
    | |_| | | | \ \   | |   / / |_) | (_| | (__|   <  __/ |
     \___/|_| |_|| |  |_|  | || .__/ \__,_|\___|_|\_\___|_|
                  \_\     /_/ | |
                              |_|

# Un{i}packer   [![PyPI: unipacker](https://badge.fury.io/py/unipacker.svg)](https://pypi.org/project/unipacker/) [![Docker Cloud Build Status](https://img.shields.io/docker/cloud/build/vfsrfs/unipacker.svg)](https://hub.docker.com/r/vfsrfs/unipacker) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.4603157.svg)](https://doi.org/10.5281/zenodo.4603157)

| | |
|---|---|
| Master  | [![Build Status](https://travis-ci.com/unipacker/unipacker.svg?branch=master)](https://travis-ci.com/github/unipacker/unipacker) |
| Dev  | [![Build Status](https://travis-ci.com/unipacker/unipacker.svg?branch=dev)](https://travis-ci.com/github/unipacker/unipacker) |

## Unpacking PE files using Unicorn Engine

The usage of runtime packers by malware authors is very common, as it is a technique that helps to hinder analysis.
Furthermore, packers are a challenge for antivirus products, as they make it impossible to identify malware by signatures
or hashes alone.

In order to be able to analyze a packed malware sample, it is often required to unpack the binary. Usually this means,
that the analyst will have to manually unpack the binary by using dynamic analysis techniques (Tools: OllyDbg, x64Dbg).
There are also some approaches for automatic unpacking, but they are all only available for Windows. Therefore when
targeting a packed Windows malware the analyst will require a Windows machine. The goal of our project is to enable
platform independent automatic unpacking by using emulation that yields runnable Windows binaries.

## Fully supported packers

- **[ASPack](http://www.aspack.com/)**: Advanced commercial packer with a high compression ratio
- **[FSG](https://www.aldeid.com/wiki/Category:Digital-Forensics/Computer-Forensics/Anti-Reverse-Engineering/Packers/FSG)**: Freeware, fast to unpack
- **[MEW](https://www.softpedia.com/get/Programming/Packers-Crypters-Protectors/MEW-SE.shtml)**: Specifically designed for small binaries
- **[MPRESS](http://www.matcode.com/mpress.htm)**: Free, more complex packer
- **[PEtite](https://www.un4seen.com/petite/)**: Freeware packer, similar to ASPack
- **[UPX](https://github.com/upx/upx)**: Cross-platform, open source packer
- **YZPack**

## Other packers
Any other packers should work as well, as long as the needed API functions are implemented in Un{i}packer. For packers that
aren't specifically known you will be asked whether you would like to manually specify the start and end addresses for emulation.
If you would like to start at the entry point declared in the PE header and just emulate until section hopping is detected,
press ```Enter```

## Showcase
We are humbled to see some active usage of Un{i}packer for research projects, university courses and other resources that teach students about malware obfuscation:

- [Tutorial video](https://youtu.be/ee5_JUIEf8Q) belonging to the Master's course "Malware Analysis and Cyber Threat Intelligence" at the Westphalian University,
  demonstrating how to analyze obfuscated malware with Un{i}packer
- [DeepReflect](https://www.usenix.org/conference/usenixsecurity21/presentation/downing): Paper presenting a tool for localizing and identifying malware
  components within a malicious binary. Its dataset relies on a Un{i}packer preprocessing step
- [BDHunter](https://dl.acm.org/doi/abs/10.1145/3433210.3457894): Paper describing a system that automatically identifies behavior dispatchers to assist triggering malicious behaviors.
  The tool requires unpacked malware samples as input, where the authors propose using Un{i}packer
- [JARV1S Disassembler](https://github.com/L1NNA/JARV1S-Disassembler): Disassembler that uses Un{i}packer as a preprocessing step
- [Anti-Anti-Virus 2](https://www.cs.virginia.edu/~cr4bd/4630/S2021/slides/20210301-slides.pdf) lecture of University of Virginia's "CS 4630: Defense Against the Dark Arts",
  using Un{i}packer as an example for unpacking techniques
- [Mastering Malware Analysis](https://www.amazon.com/Mastering-Malware-Analysis-practical-cybercrime/dp/1803240245): The second edition of this comprehensive guide to malware analysis by
  Alexey Kleymenov and Amr Thabet also explains how unpacking and deobfuscation works, mentioning Un{i}packer as a suitable tool for several popular packers
- [Malflow](https://link.springer.com/chapter/10.1007/978-981-96-3531-3_9): Paper presenting a static analysis method to classify malware families. Its dataset relies, among others, on a Un{i}packer preprocessing step. The authors publish the experiment's full dataset on [Kaggle](https://www.kaggle.com/datasets/amester/malflow), containing analysis of unpacked samples from BODMAS: Radare2 disassembled objects, instructions statistics, malware transformed into RGB images, and more.
- [PhD research](https://attilamester.github.io/call-graph/): thesis and related static analysis research projects, some of them using Un{i}packer for malware preprocessing. 

If you are using Un{i}packer for additional projects and would like them featured in this list, we would love to hear from you!

## Usage

### Quick Start
Install Un{i}packer and start analyzing packed malware in minutes:

```bash
# Install YARA (Ubuntu/Debian)
sudo apt-get install libyara-dev

# Install unipacker
pip install unipacker

# Run unipacker
unipacker
```

For other operating systems, see the [Installation Guide](#installation) below.

### Basic Example
```bash
# Analyze a packed binary
unipacker /path/to/packed_malware.exe

# For interactive analysis, start the shell
unipacker
```

## Installation

### Prerequisites
Un{i}packer requires YARA to be installed on your system:

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install libyara-dev
```

**macOS:**
```bash
brew install yara
```

**Windows:**
Download and install YARA from the [official releases](https://github.com/VirusTotal/yara/releases).

### Normal Installation
```bash
pip install unipacker
```

### Development Installation
For development or to get the latest features:

```bash
# Clone the repository
git clone https://github.com/unipacker/unipacker.git
cd unipacker

# Install in development mode
pip install -e .

# Or install with development dependencies
pip install -e .[dev]
```

### Using Docker
Run Un{i}packer in a containerized environment:

```bash
# Run with sample directory mounted
docker run -it -v ~/malware_samples:/root/unipacker/samples vfsrfs/unipacker

# Access samples in the container via /root/unipacker/samples
```

### Troubleshooting

**Common Issues:**

1. **YARA not found**: Ensure YARA is properly installed for your system
2. **Permission errors**: Try installing with `--user` flag: `pip install --user unipacker`
3. **Python version**: Un{i}packer requires Python 3.8 or newer

**For more help:**
- Check the [Wiki](https://github.com/unipacker/unipacker/wiki) for detailed documentation
- Use the built-in help: `unipacker --help`
- Report issues on [GitHub](https://github.com/unipacker/unipacker/issues)

### RESTful API
A 3rd party wrapper created by @rpgeeganage allows to unpack samples by sending a request to a RESTful server: [https://github.com/rpgeeganage/restful4up](https://github.com/rpgeeganage/restful4up)
