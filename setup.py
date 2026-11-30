import setuptools


requires = [
    'base58>=2.1.1',
    'binary-helpers>=0.0.4',
    'coincurve>=21.0.0',
    'pycryptodomex>=3.24.2',
    'cryptography>=50.0.2',
]

tests_require = [
    'flake8>=7.5.0',
    'flake8-import-order>=0.19.2',
    'flake8-print>=5.0.0',
    'flake8-quotes>=3.4.0',
    'pytest>=9.2.0',
    'pytest-cov>=7.1.0',
]

extras_require = {
    'test': tests_require,
    'dev': requires + tests_require
}

setuptools.setup(
    name='arkecosystem-crypto',
    description='A simple Cryptography Implementation in Python for the Ark Blockchain.',
    version='2.0.0',
    author='Ark Ecosystem',
    author_email='info@ark.io',
    url='https://github.com/ArkEcosystem/python-crypto',
    packages=setuptools.find_packages(exclude=['tests', 'tests.*', 'crypto/thirdparty/bls-signatures'])
        + ['crypto/thirdparty/bls-signatures/python-impl'],
    include_package_data=True,
    python_requires='>=3.11',
    install_requires=requires,
    extras_require=extras_require,
)
