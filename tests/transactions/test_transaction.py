import json

import pytest

from crypto.exceptions import ArkInvalidTransaction
from crypto.identity.public_key import PublicKey
from crypto.transactions.builder.multi_signature_registration import MultiSignatureRegistration
from crypto.transactions.builder.transfer import Transfer
from crypto.transactions.transaction import Transaction


def test_transaction_serialize(transaction_type_0):
    transaction = Transaction(**transaction_type_0)
    serialized = transaction.serialize(False, True, False)
    assert serialized == transaction_type_0['serialized']


def test_transaction_deserialize(transaction_type_0):
    transaction = Transaction()
    deserialized = transaction.deserialize(transaction_type_0['serialized'])
    data = deserialized.to_dict()
    assert data['amount'] == transaction_type_0['amount']
    assert data['senderPublicKey'] == transaction_type_0['senderPublicKey']
    assert data['recipientId'] == transaction_type_0['recipientId']
    assert data['id'] == transaction_type_0['id']
    assert data['fee'] == transaction_type_0['fee']
    assert data['signature'] == transaction_type_0['signature']
    assert data['version'] == transaction_type_0['version']
    assert data['network'] == transaction_type_0['network']
    assert data['type'] == transaction_type_0['type']
    assert data['typeGroup'] == transaction_type_0['typeGroup']
    assert data['nonce'] == transaction_type_0['nonce']


def _signed_transfer():
    transaction = Transfer(recipientId='AGeYmgbg2LgGxRW2vNNJvQ88PknEJsYizC', amount=200000000)
    transaction.set_nonce(1)
    transaction.schnorr_sign('this is a top secret passphrase')
    return transaction


def test_transaction_to_json(transaction_type_0):
    transaction = Transaction(**transaction_type_0)
    data = json.loads(transaction.to_json())
    assert data == transaction.to_dict()
    assert data['id'] == transaction_type_0['id']


def test_transaction_deserialize_second_signature():
    transaction = _signed_transfer()
    transaction.second_sign('this is a second secret passphrase')

    serialized = transaction.transaction.serialize(False, False, True)
    deserialized = Transaction().deserialize(serialized)

    assert deserialized.signature == transaction.transaction.signature.decode()
    assert deserialized.signSignature == transaction.transaction.signSignature.decode()


def test_transaction_deserialize_second_signature_keeps_the_id():
    transaction = _signed_transfer()
    transaction.second_sign('this is a second secret passphrase')

    serialized = transaction.transaction.serialize(False, False, True)
    deserialized = Transaction().deserialize(serialized)

    assert deserialized.id == transaction.transaction.id
    assert deserialized.id == deserialized.get_id()


def test_transaction_deserialize_without_signature(transaction_type_0):
    serialized = Transaction(**transaction_type_0).serialize()
    deserialized = Transaction().deserialize(serialized)

    assert deserialized.signature is None
    assert deserialized.signSignature is None
    assert deserialized.recipientId == transaction_type_0['recipientId']


def test_transaction_verify_schnorr_invalid():
    transaction = _signed_transfer()
    transaction.set_amount(1)

    with pytest.raises(ArkInvalidTransaction, match='Transaction could not be verified'):
        transaction.schnorr_verify()


def test_transaction_verify_schnorr_second_signature():
    transaction = _signed_transfer()
    transaction.second_sign('this is a second secret passphrase')
    second_public_key = PublicKey.from_passphrase('this is a second secret passphrase')

    assert transaction.schnorr_verify_second(second_public_key) is True


def test_transaction_verify_schnorr_second_signature_invalid():
    transaction = _signed_transfer()
    transaction.second_sign('this is a second secret passphrase')
    wrong_public_key = PublicKey.from_passphrase('this is a top secret passphrase')

    with pytest.raises(ArkInvalidTransaction, match='Transaction could not be verified'):
        transaction.schnorr_verify_second(wrong_public_key)


def test_transaction_verify_schnorr_multisig_invalid():
    public_key = PublicKey.from_passphrase('this is a top secret passphrase 1')

    transaction = MultiSignatureRegistration()
    transaction.set_sender_public_key(public_key)
    transaction.set_nonce(1)
    transaction.set_min(1)
    transaction.add_participant(public_key)
    transaction.multi_sign('this is a top secret passphrase 1', 0)
    transaction.schnorr_sign('this is a top secret passphrase 1')
    transaction.set_min(2)

    with pytest.raises(ArkInvalidTransaction, match='Transaction could not be verified'):
        transaction.schnorr_verify_multisig()
