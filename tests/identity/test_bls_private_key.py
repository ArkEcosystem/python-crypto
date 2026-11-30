import pytest

from crypto.identity.bls_public_key import BLSPrivateKey


def test_private_key_from_passphrase(validator):
    private_key = BLSPrivateKey.from_passphrase(validator['passphrase']).to_hex()

    assert private_key == validator['bls_private_key']


def test_many_private_keys_from_passphrase(bls_keys):
    for bls_private_key in bls_keys:
        private_key = BLSPrivateKey.from_passphrase(bls_private_key['passphrase']).to_hex()

        assert private_key == bls_private_key['bls_private_key']


def test_private_key_from_passphrase_without_valid_checksum():
    private_key = BLSPrivateKey.from_passphrase(' '.join(['abandon'] * 12)).to_hex()

    assert private_key == '2dd802df897c60309cb17a2e0f602827ca6fd3afe9cce050c856c1d46a8e37c0'


@pytest.mark.parametrize('passphrase', [
    'this is a top secret passphrase',
    ' '.join(['abandon'] * 13),
    ' '.join(['abandon'] * 25),
])
def test_private_key_from_passphrase_with_invalid_word_count(passphrase):
    with pytest.raises(ValueError, match='Invalid mnemonic'):
        BLSPrivateKey.from_passphrase(passphrase)
