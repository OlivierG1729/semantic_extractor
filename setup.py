from setuptools import setup, find_packages

setup(
    name="semantic_extractor",
    version="0.1.0",
    author="Olivier",
    description="Package d'extraction sémantique modulaire pour Python",
    packages=find_packages(),
    install_requires=[
        "spacy>=3.7.0",
        "networkx",
        "pyvis",
    ],
    python_requires=">=3.9",
)
