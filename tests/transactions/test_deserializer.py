from binascii import unhexlify

import pytest

from crypto.configuration.network import set_network
from crypto.networks.devnet import Devnet
from crypto.transactions.builder.transfer import Transfer
from crypto.transactions.deserializer import Deserializer

set_network(Devnet)


def test_deserializer_with_vendor_field():
    transaction = Transfer(
        recipientId='AGeYmgbg2LgGxRW2vNNJvQ88PknEJsYizC',
        amount=200000000,
        vendorField='hello',
    )
    transaction.set_nonce(1)
    transaction.schnorr_sign('this is a top secret passphrase')
    serialized = transaction.transaction.serialize(False, True, True)

    actual = Deserializer(serialized).deserialize()

    assert actual.vendorFieldHex == 'hello'.encode().hex().encode()
    assert actual.recipientId == 'AGeYmgbg2LgGxRW2vNNJvQ88PknEJsYizC'
    assert actual.amount == 200000000
    assert actual.signature == transaction.transaction.signature.decode()
    assert actual.id == transaction.transaction.id
    assert actual.serialize(False, True, True) == serialized

    actual.verify_schnorr()  # if no exception is raised, it means the transaction is valid


def test_deserializer_with_multibyte_vendor_field():
    transaction = Transfer(
        recipientId='AGeYmgbg2LgGxRW2vNNJvQ88PknEJsYizC',
        amount=200000000,
        vendorField='héllo',
    )
    transaction.set_nonce(1)
    transaction.schnorr_sign('this is a top secret passphrase')
    serialized = transaction.transaction.serialize(False, True, True)

    actual = Deserializer(serialized).deserialize()

    assert unhexlify(actual.vendorFieldHex).decode() == 'héllo'
    assert actual.recipientId == 'AGeYmgbg2LgGxRW2vNNJvQ88PknEJsYizC'
    assert actual.id == transaction.transaction.id

    actual.verify_schnorr()  # if no exception is raised, it means the transaction is valid


def test_deserializer_with_unsupported_version(transaction_type_0):
    # replace the version byte (02) that follows the 0xff marker
    serialized = 'ff01' + transaction_type_0['serialized'][4:]

    with pytest.raises(Exception, match=r'should this ever happen\?'):
        Deserializer(serialized).deserialize()
