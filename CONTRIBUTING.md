# Contributing to Un{i}packer

Thank you for your interest in contributing to Un{i}packer! This document provides guidelines and information for contributors.

## Development Setup

### Prerequisites
- Python 3.8 or higher
- YARA development libraries
- Git

### Setting up the Development Environment

1. **Clone the repository:**
   ```bash
   git clone https://github.com/unipacker/unipacker.git
   cd unipacker
   ```

2. **Install development dependencies:**
   ```bash
   pip install -e .[dev]
   # or
   pip install -r requirements-dev.txt
   ```

3. **Install pre-commit hooks (optional but recommended):**
   ```bash
   pre-commit install
   ```

### Running Tests

```bash
# Run all tests
python -m pytest

# Run specific test
python -m pytest Tests/test_unpacker.py::IntegrityTest::test_integrity

# Run tests with coverage
python -m pytest --cov=unipacker
```

### Code Quality

We use several tools to maintain code quality:

- **Black** for code formatting
- **isort** for import sorting  
- **flake8** for linting

```bash
# Format code
black unipacker/

# Sort imports
isort unipacker/

# Lint code
flake8 unipacker/
```

### Making Changes

1. **Create a feature branch:**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes** following the code style guidelines

3. **Add or update tests** for your changes

4. **Run the test suite** to ensure everything works:
   ```bash
   python -m pytest
   ```

5. **Commit your changes:**
   ```bash
   git add .
   git commit -m "Add: Brief description of your changes"
   ```

6. **Push and create a Pull Request**

### Pull Request Guidelines

- Provide a clear description of the changes
- Include tests for new functionality
- Update documentation if needed
- Ensure all CI checks pass
- Keep commits focused and atomic

### Reporting Issues

When reporting issues, please include:
- Python version
- Operating system
- Un{i}packer version
- Steps to reproduce the issue
- Expected vs. actual behavior
- Relevant error messages or logs

### Adding New Packers

To add support for a new packer:

1. Study the packer's behavior and unpacking process
2. Add detection rules in the appropriate module
3. Implement unpacking logic
4. Add tests with sample binaries
5. Update documentation

## Code Style Guidelines

- Follow PEP 8 with 120-character line limit
- Use meaningful variable and function names
- Add docstrings for public functions and classes
- Keep functions focused and reasonably sized
- Handle errors gracefully with appropriate logging

## Community

- Be respectful and constructive in discussions
- Help newcomers and answer questions
- Share your experiences and use cases
- Contribute to documentation improvements

Thank you for contributing to Un{i}packer!