"""
Script de configuración para el Sistema de Simulación
Creado por: Antonio Az
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="simulacion-variables-montecarlo",
    version="1.0.0",
    author="Antonio Az",
    author_email="",
    description="Sistema de Simulación de Variables Aleatorias y Monte Carlo",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/antonioaz/SimulacionApp",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Education",
        "Topic :: Scientific/Engineering :: Mathematics",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "simulacion-app=main:main",
        ],
    },
    include_package_data=True,
    project_urls={
        "Source": "https://github.com/antonioaz/SimulacionApp",
    },
)