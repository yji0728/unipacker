"""
Legacy setup.py for backward compatibility.
Modern configuration is in pyproject.toml.
"""

import os
import re
from setuptools import setup, find_packages

# Read version from __init__.py without importing the module
def get_version():
    init_file = os.path.join(os.path.dirname(__file__), 'unipacker', '__init__.py')
    with open(init_file, 'r', encoding='utf-8') as f:
        content = f.read()
    match = re.search(r'__VERSION__\s*=\s*[\'"]([^\'"]*)[\'"]', content)
    if match:
        return match.group(1)
    raise RuntimeError('Unable to find version string.')

__VERSION__ = get_version()
__NAME__ = 'unipacker'

with open('README.md', encoding='utf-8') as readme_file:
    README = readme_file.read()

setup(
    name=__NAME__,
    version=__VERSION__,
    python_requires='>=3.8',
    author='Un{i}packer Team',
    author_email='masrepus97@gmail.com',
    description='Automatic and platform-independent unpacker for Windows binaries based on emulation',
    long_description=README,
    long_description_content_type='text/markdown',
    license='GPL-2.0',
    url='https://github.com/unipacker/unipacker',
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        'yara-python',
        'pefile',
        'cmd2>=2.0.0,<3.0.0',  # Allow newer versions within major version
        'unicorn-unipacker==1.0.3b7',
        'capstone',
        'colorama',
        'pyreadline; platform_system == "Windows"',
        'gnureadline; platform_system == "Darwin"',
    ],
    extras_require={
        'dev': [
            'pytest>=7.0.0',
            'pytest-cov',
            'black',
            'isort',
            'flake8',
            'pre-commit',
        ]
    },
    test_suite='Tests',
    entry_points={
        'console_scripts': [
            'unipacker=unipacker.shell:main'
        ]
    },
    package_data={
        'unipacker': ['*', 'DLLs/*']
    },
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: Information Technology',
        'Intended Audience :: Science/Research',
        'License :: OSI Approved :: GNU General Public License v2 (GPLv2)',
        'Operating System :: OS Independent',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Topic :: Security',
        'Topic :: Software Development :: Libraries :: Python Modules',
    ],
)
