#!/usr/bin/env python3
"""
Setup script for TextTransform.
Installs 'texttransform' CLI command.
"""

from setuptools import setup

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="texttransform",
    version="1.0.0",
    description="Universal Text Transformation & Encoding Toolkit - 64 transforms, zero dependencies",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="ATLAS (Team Brain) for Logan Smith / Metaphy LLC",
    license="MIT",
    python_requires=">=3.8",
    py_modules=["texttransform"],
    entry_points={
        "console_scripts": [
            "texttransform=texttransform:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Environment :: Console",
        "Topic :: Text Processing",
        "Topic :: Utilities",
    ],
)
