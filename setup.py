from setuptools import setup, find_packages

setup(
    name="harvesttable",
    version="1.2.0",
    description="Restaurant reservations, ordering and kitchen management",
    packages=find_packages(),
    install_requires=["Flask>=1.0"],
)
