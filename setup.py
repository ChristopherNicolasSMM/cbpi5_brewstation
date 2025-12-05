from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="cbpi5-brewstation",
    version="1.0.0",
    description="Plugin BrewStation com suporte a subplugins para CraftBeerPi 5",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="CraftBeerPi Community",
    packages=find_packages(),
    install_requires=[
        "craftbeerpi5",
    ],
    include_package_data=True,
    package_data={
        'cbpi5_brewstation': ['config.yaml', 'static/*'],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
    ],
    python_requires=">=3.8",
)

