"""
Setup script for Technical Analysis System
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="technical-analysis-system",
    version="1.0.0",
    author="Technical Analysis Team",
    author_email="",
    description="A comprehensive technical analysis tool for stocks and commodities",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/technical-analysis-system",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Financial and Insurance Industry",
        "Topic :: Office/Business :: Financial :: Investment",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
    ],
    python_requires=">=3.7",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "analyze-stock=simple_analyzer:main",
        ],
    },
    keywords="technical analysis, stocks, candlestick patterns, MACD, trend analysis",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/technical-analysis-system/issues",
        "Source": "https://github.com/yourusername/technical-analysis-system",
        "Documentation": "https://github.com/yourusername/technical-analysis-system#readme",
    },
)
