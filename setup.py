from setuptools import setup, find_packages

setup(
    name="task-manager-cli",
    version="1.0.0",
    packages=find_packages(),
    install_requires=["click>=8.0"],
    entry_points={
        "console_scripts": [
            "task=task_manager.cli:cli",
        ],
    },
)
