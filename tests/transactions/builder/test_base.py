import json

from crypto.configuration.network import set_network
from crypto.constants import HTLC_LOCK_EXPIRATION_TYPE, TRANSACTION_TYPE_GROUP
from crypto.networks.devnet import Devnet
from crypto.transactions.builder.transfer import Transfer

set_network(Devnet)


def _transfer():
    return Transfer(recipientId='AGeYmgbg2LgGxRW2vNNJvQ88PknEJsYizC', amount=200000000)


def test_to_json():
    transaction = _transfer()
    transaction.set_nonce(1)
    transaction.schnorr_sign('this is a top secret passphrase')

    data = json.loads(transaction.to_json())

    assert data == transaction.to_dict()
    assert data['nonce'] == 1
    assert data['signature']


def test_set_expiration_with_int():
    transaction = _transfer()
    transaction.set_expiration(1573455822)

    assert transaction.transaction.expiration == 1573455822


def test_set_expiration_with_expiration_type():
    transaction = _transfer()

    transaction.set_expiration(HTLC_LOCK_EXPIRATION_TYPE.EPOCH_TIMESTAMP)
    assert transaction.transaction.expiration == 1

    transaction.set_expiration(HTLC_LOCK_EXPIRATION_TYPE.BLOCK_HEIGHT)
    assert transaction.transaction.expiration == 2


def test_set_type_group_with_int():
    transaction = _transfer()
    transaction.set_type_group(1000)

    assert transaction.transaction.typeGroup == 1000


def test_set_type_group_with_type_group():
    transaction = _transfer()

    transaction.set_type_group(TRANSACTION_TYPE_GROUP.TEST)
    assert transaction.transaction.typeGroup == 0

    transaction.set_type_group(TRANSACTION_TYPE_GROUP.RESERVED)
    assert transaction.transaction.typeGroup == 1000
