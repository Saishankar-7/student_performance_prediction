from setuptools import setup, find_packages
from typing import List
HYPEN_E_DOT = "-e ."
def get_requirements(file_path: str) -> List[str]:
    requirements = []
    with open(file_path, "r") as file:
        requirements = file.read().splitlines()
        if HYPEN_E_DOT in requirements:
            requirements.remove(HYPEN_E_DOT)
    return requirements
setup(
    name="Student Performance prediction",
    version="0.1.0",
    description="A machine learning project to predict student performance based on various factors.",
    author="Sai Sankar",
    author_email="tumpalasaisankar@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements("requirements.txt")
)