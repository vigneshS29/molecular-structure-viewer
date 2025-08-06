#!/usr/bin/env python3
"""
Setup script for Molecular Structure Viewer
"""

from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="molecular-structure-viewer",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A modern GUI application for viewing molecular and crystal structures",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/molecular-structure-viewer",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Chemistry",
        "Topic :: Scientific/Engineering :: Physics",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
    install_requires=read_requirements(),
    entry_points={
        "console_scripts": [
            "structure-viewer=viz:main",
            "molecular-viewer=run_viewer:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
    keywords="molecular, structure, visualization, chemistry, physics, ase, crystal",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/molecular-structure-viewer/issues",
        "Source": "https://github.com/yourusername/molecular-structure-viewer",
        "Documentation": "https://github.com/yourusername/molecular-structure-viewer#readme",
    },
) 