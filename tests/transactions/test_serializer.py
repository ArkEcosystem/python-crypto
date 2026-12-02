import pytest

from crypto.exceptions import ArkSerializerException
from crypto.transactions.serializer import Serializer


def test_serializer_without_transaction():
    with pytest.raises(ArkSerializerException, match='No transaction data provided'):
        Serializer({})


def test_serializer_with_vendor_field(transaction_type_0):
    transaction = dict(transaction_type_0, vendorField='hello')

    result = Serializer(transaction).serialize(False, True)

    # vendor field length (05) followed by the vendor field, after the fee
    assert '809698000000000005' + 'hello'.encode().hex() in result


def test_serializer_with_multibyte_vendor_field(transaction_type_0):
    transaction = dict(transaction_type_0, vendorField='héllo')

    result = Serializer(transaction).serialize(False, True)

    # the length is in bytes, and "é" is 2 bytes
    assert '809698000000000006' + 'héllo'.encode().hex() in result


def test_serializer_with_vendor_field_hex(transaction_type_0):
    with_vendor_field = dict(transaction_type_0, vendorField='hello')
    with_vendor_field_hex = dict(transaction_type_0, vendorFieldHex='hello'.encode().hex())

    result = Serializer(with_vendor_field_hex).serialize(False, True)

    assert result == Serializer(with_vendor_field).serialize(False, True)


def test_serializer_with_second_signature(transaction_type_0):
    second_signature = 'ab' * 64
    transaction = dict(transaction_type_0, secondSignature=second_signature)

    assert Serializer(transaction).serialize(False, False) == \
        transaction_type_0['serialized'] + second_signature
    assert Serializer(transaction).serialize(False, True) == transaction_type_0['serialized']
