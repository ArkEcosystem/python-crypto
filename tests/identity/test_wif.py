from crypto.identity.wif import wif_from_passphrase
from crypto.networks.devnet import Devnet
from crypto.networks.testnet import Testnet


def test_wif_from_passphrase(identity):
    result = wif_from_passphrase(identity['passphrase'])
    assert result == identity['data']['wif']


def test_wif_from_passphrase_with_network_wif(identity):
    result = wif_from_passphrase(identity['passphrase'], Devnet.wif)
    assert result == identity['data']['wif']
    assert wif_from_passphrase(identity['passphrase'], Testnet.wif) != result
