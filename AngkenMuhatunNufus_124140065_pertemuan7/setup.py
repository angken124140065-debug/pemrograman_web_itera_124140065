import os
from setuptools import setup, find_packages

here = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(here, 'README.txt'), encoding='utf-8') as f:
    README = f.read()
with open(os.path.join(here, 'CHANGES.txt'), encoding='utf-8') as f:
    CHANGES = f.read()

with open(os.path.join(here, 'requirements.txt'), encoding='utf-8') as f:
    requires = [line.strip() for line in f if line.strip() and not line.startswith('#')]

setup(
    name='pyramid_mahasiswa',
    version='0.1',
    description='REST API Inventaris Produk',
    long_description=README + '\n\n' + CHANGES,
    packages=find_packages(),
    include_package_data=True,
    zip_safe=False,
    install_requires=requires,
    extras_require={'testing': ['pytest', 'WebTest']},
    entry_points={
        'paste.app_factory': ['main = pyramid_mahasiswa:main'],
        'console_scripts': [
            'initialize_pyramid_mahasiswa_db = pyramid_mahasiswa.scripts.initialize_db:main',
        ],
    },
)
