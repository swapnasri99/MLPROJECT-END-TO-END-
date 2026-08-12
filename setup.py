from setuptools import find_packages,setup

from typing import List

HYPEN_E_DOT = "-e ."

def get_requirements(file_path:str) -> List[str]:
    """this function will return list of requirements"""
    requirements = []
    with open(file_path) as file_obj:
        requirements = file_obj.readlines() # with readlines after reading each and every line it will read the /n also
        requirements = [req.replace("\n","") for req in requirements]

    if HYPEN_E_DOT in requirements:
        requirements.remove(HYPEN_E_DOT)

    return requirements

setup(
    name = "mlproject",
    version="0.0.1",
    author="Swapna Sri",
    packages=find_packages(),
    #install_requires=['pandas','numpy','seaborn'] this is not feasible always 
    install_requires= get_requirements("requirements.txt")

)