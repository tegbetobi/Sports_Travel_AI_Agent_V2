from setuptools import setup,find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="SPORTS TRAVEL AGENT",
    version="0.1",
    author="Tobi",
    packages=find_packages(),
    install_requires = requirements,
)


'''
What is the purpose of setup.py in this project?
setup.py makes the project installable as a Python package. It defines metadata like the project name and version, 
finds the internal packages, and installs dependencies from requirements.txt
Your setup.py tells Python how to install your project.

setup() is the main function used to define your project metadata and installation behavior.


find_packages() automatically finds Python packages in your project.
A Python package is usually a folder containing an __init__.py file.
For your project, it may find packages like:
app
app.backend
app.common
app.config
app.core

install_requires This tells Python which external libraries your project needs.
So when your project is installed, Python also installs required packages like FastAPI, LangChain, Streamlit, etc.


'''