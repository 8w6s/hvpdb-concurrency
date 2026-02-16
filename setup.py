from setuptools import setup, find_packages

setup(
    name="hvpdb-concurrency",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "hvpdb>=1.0.7",
        "portalocker>=2.7.0"
    ],
    entry_points={
        'hvpdb.plugins': [
            'concurrency = hvpdb_concurrency:ConcurrencyPlugin',
        ],
    },
    author="HVPDB Team",
    description="Concurrency and high-availability plugin for HVPDB",
)
