# Changelog

All notable changes to Un{i}packer will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Modern GitHub Actions CI/CD pipeline replacing Travis CI
- pyproject.toml for modern Python packaging
- Comprehensive development documentation (CONTRIBUTING.md)
- Examples directory with programmatic usage examples
- Pre-commit hooks configuration
- Development requirements file
- Enhanced CLI with better argument parsing and help

### Changed
- Updated Python requirement to >=3.8 (was >=3.10) for broader compatibility
- Updated cmd2 dependency to allow newer versions (>=2.0.0,<3.0.0)
- Improved README with better installation and troubleshooting guides
- Enhanced setup.py with flexible dependency versions and better metadata

### Fixed
- Improved error handling and user feedback in CLI

### Infrastructure
- Replaced deprecated Travis CI with GitHub Actions
- Added code quality checks (Black, isort, flake8)
- Updated gitignore for modern Python development practices

## [1.0.7] - Previous Release

### Features
- Automatic unpacking of various packer formats
- Support for ASPack, FSG, MEW, MPRESS, PEtite, UPX, YZPack
- Interactive shell interface
- Cross-platform compatibility
- Docker support

[Unreleased]: https://github.com/unipacker/unipacker/compare/v1.0.7...HEAD
[1.0.7]: https://github.com/unipacker/unipacker/releases/tag/v1.0.7