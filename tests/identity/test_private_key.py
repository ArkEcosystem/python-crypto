import pytest

from crypto.identity.private_key import PrivateKey
from crypto.identity.wif import WIF


def test_private_key_from_passphrase(identity):
    private_key = PrivateKey.from_passphrase(identity['passphrase'])
    assert isinstance(private_key, PrivateKey)
    assert private_key.to_hex() == identity['data']['private_key']


def test_private_key_from_hex(identity):
    private_key = PrivateKey.from_hex(identity['data']['private_key'])
    assert isinstance(private_key, PrivateKey)
    assert private_key.to_hex() == identity['data']['private_key']


def test_sign_compact(sign_compact):
    private_key = PrivateKey.from_passphrase(sign_compact['passphrase'])

    message = bytes.fromhex(sign_compact['data']['message'])
    signature = private_key.sign(message)

    assert signature[0] == sign_compact['data']['v']
    assert signature[1:33] == bytes.fromhex(sign_compact['data']['r'])
    assert signature[33:] == bytes.fromhex(sign_compact['data']['s'])


def test_it_should_parse_the_private_key_from_wif(identity):
    private_key = PrivateKey.from_wif(identity['data']['wif'])
    assert isinstance(private_key, PrivateKey)
    assert private_key.to_hex() == identity['data']['private_key']


def test_it_should_reject_a_wif_from_another_network(identity):
    wif = WIF.from_passphrase(identity['passphrase'], '82')

    with pytest.raises(ValueError, match='Invalid network version: 82'):
        PrivateKey.from_wif(wif)
