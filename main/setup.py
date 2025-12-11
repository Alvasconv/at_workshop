"""
Setup configuration for the To-Do List Manager project.
"""

from setuptools import setup, find_packages

setup(
    name="todo-list-manager",
    version="1.0.0",
    description="A command-line To-Do List Manager with Behave and pytest testing",
    author="Development Team",
    python_requires=">=3.6",
    py_modules=["todo_list"],
    install_requires=[
        "behave>=1.2.6",
        "pytest>=7.4.3",
    ],
    entry_points={
        "console_scripts": [
            "todo-manager=todo_list:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
