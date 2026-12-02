from crypto.identity.address import (
    address_from_passphrase, address_from_private_key, address_from_public_key, validate_address
)
from crypto.networks.devnet import Devnet
from crypto.networks.mainnet import Mainnet


def test_address_from_public_key(identity):
    address = address_from_public_key(identity['data']['public_key'])
    assert address == identity['data']['address']


def test_address_from_private_key(identity):
    address = address_from_private_key(identity['data']['private_key'])
    assert address == identity['data']['address']


def test_address_from_passphrase(identity):
    address = address_from_passphrase(identity['passphrase'])
    assert address == identity['data']['address']


def test_validate_address(identity):
    assert validate_address(identity['data']['address']) is True


def test_address_from_public_key_with_network_version(identity):
    address = address_from_public_key(identity['data']['public_key'], Devnet.version)
    assert address == identity['data']['address']
    assert address_from_public_key(identity['data']['public_key'], Mainnet.version) != address


def test_address_from_private_key_with_network_version(identity):
    address = address_from_private_key(identity['data']['private_key'], Devnet.version)
    assert address == identity['data']['address']
    assert address_from_private_key(identity['data']['private_key'], Mainnet.version) != address


def test_address_from_passphrase_with_network_version(identity):
    address = address_from_passphrase(identity['passphrase'], Devnet.version)
    assert address == identity['data']['address']
    assert address_from_passphrase(identity['passphrase'], Mainnet.version) != address


def test_validate_address_with_network_version(identity):
    assert validate_address(identity['data']['address'], Devnet.version) is True
    assert validate_address(identity['data']['address'], Mainnet.version) is False
