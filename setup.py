from setuptools import setup,find_packages
setup(name="ambient",version="2.0.0",author="bad-antics",description="Ambient sound generation and acoustic environment simulation",packages=find_packages(where="src"),package_dir={"":"src"},python_requires=">=3.8")
