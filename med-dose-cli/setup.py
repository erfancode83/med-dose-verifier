from setuptools import setup, find_packages

setup(
    name="med-dose-cli",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "click",
        "pydantic",
        "requests",
        "python-dotenv",
    ],
    entry_points={
        "console_scripts": [
            "med-dose=med_dose.cli:main",
        ],
    },
)