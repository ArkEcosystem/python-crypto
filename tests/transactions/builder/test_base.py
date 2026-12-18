import json

from crypto.configuration.network import set_network
from crypto.constants import TRANSACTION_TYPE_GROUP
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


def test_set_expiration():
    transaction = _transfer()
    transaction.set_expiration(1573455822)

    assert transaction.transaction.expiration == 1573455822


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


def test_schnorr_sign_again_gives_a_valid_signature():
    transaction = Transfer(recipientId='AGeYmgbg2LgGxRW2vNNJvQ88PknEJsYizC', amount=200000000)
    transaction.set_nonce(1)
    transaction.schnorr_sign('this is a top secret passphrase')
    first_signature = transaction.transaction.signature

    transaction.schnorr_sign('this is a top secret passphrase')

    assert transaction.transaction.signature == first_signature
    assert transaction.schnorr_verify()


def test_schnorr_sign_again_after_a_change_gives_a_valid_signature():
    transaction = Transfer(recipientId='AGeYmgbg2LgGxRW2vNNJvQ88PknEJsYizC', amount=200000000)
    transaction.set_nonce(1)
    transaction.schnorr_sign('this is a top secret passphrase')

    transaction.set_amount(300000000)
    transaction.schnorr_sign('this is a top secret passphrase')

    assert transaction.schnorr_verify()
    assert transaction.transaction.id == transaction.transaction.get_id()
