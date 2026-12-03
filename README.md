# Ark Python - Crypto

<p align="center">
    <img src="./banner.png" />
</p>

> A simple Cryptography Implementation in Python for the Ark Blockchain.

[![Build Status](https://badgen.now.sh/circleci/github/ArkEcosystem/python-crypto)](https://circleci.com/gh/ArkEcosystem/python-crypto)
[![Codecov](https://badgen.now.sh/codecov/c/github/arkecosystem/python-crypto)](https://codecov.io/gh/arkecosystem/python-crypto)
[![Latest Version](https://badgen.now.sh/github/release/ArkEcosystem/python-crypto)](https://github.com/ArkEcosystem/python-crypto/releases/latest)
[![License: MIT](https://badgen.now.sh/badge/license/MIT/green)](https://opensource.org/licenses/MIT)

> Lead Maintainer: [Brian Faust](https://github.com/faustbrian)

## Guide for contributing

1. Fork the repository on GitHub.
2. Run the tests to confirm they all pass on your system. If they don’t, you’ll need to investigate why they fail. If you’re unable to diagnose this yourself raise it as a bug report.
3. Make your change.
4. Write tests that demonstrate your bug or feature.
5. Run the entire test suite again, confirming that all tests pass including the ones you just added, and run `make lint` to check for lint errors.
6. Send a GitHub Pull Request. GitHub Pull Requests are the expected method of code collaboration on this project.

If you have any questions, requests or ideas open an issue or ask us in #developers channel on the [ArkEcosystem Discord](https://discord.ark.io/).

## Documentation

You can find installation instructions and detailed instructions on how to use this package at the [dedicated documentation site](https://ark.dev/docs/sdk/python/crypto/intro).

## Releases

Releases are published to [PyPI](https://pypi.org/project/arkecosystem-crypto/) by a GitHub action that runs when a commit prefixed with `release:` lands on `master`.

1. Update `version` in `setup.py`, e.g. `version='2.1.0'`.
2. Move the `Unreleased` entries in `CHANGELOG.md` under a heading for the new version, e.g. `## 2.1.0 - 2026-12-03`.
3. Open a PR into `master` titled with the version, e.g. `release: 2.1.0`, and make sure the merge commit message starts with `release:`.

PyPI does not accept a version that has already been published, so the release fails if the version has not been bumped.

## Security

If you discover a security vulnerability within this package, please send an e-mail to security@ark.io. All security vulnerabilities will be promptly addressed.

## Credits

This project exists thanks to all the people who [contribute](../../contributors).

## License

[MIT](LICENSE) © [ARK Ecosystem](https://ark.io)
