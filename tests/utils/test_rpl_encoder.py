import pytest

from crypto.utils.rlp_encoder import RlpEncoder
from crypto.utils.transaction_utils import TransactionUtils


def test_encode_function_call(load_transaction_fixture):
    fixture = load_transaction_fixture('transactions/transfer')

    # Calls RlpEncoder.encode() with the given transaction
    transaction_hash = TransactionUtils.to_buffer(fixture['data'])

    assert transaction_hash.decode() == fixture['serialized']


def test_encoding_str():
    encoded = RlpEncoder.encode('testing')

    assert encoded == '8774657374696e67'


def test_encoding_bytes():
    encoded = RlpEncoder.encode(b'testing')

    assert encoded == '8774657374696e67'


def test_encoding_list():
    encoded = RlpEncoder.encode(['testing'])

    assert encoded == 'c88774657374696e67'


def test_encoding_int():
    encoded = RlpEncoder.encode('123456')

    assert encoded == '86313233343536'


def test_encoding_bytes_starting_with_0x():
    encoded = RlpEncoder.encode(bytes.fromhex('3078ab'))

    assert encoded == '833078ab'


def test_encoding_hex_str():
    encoded = RlpEncoder.encode('0x3078ab')

    assert encoded == '833078ab'


def test_encoding_empty_hex_str():
    assert RlpEncoder.encode('0x') == '80'


def test_encoding_odd_length_hex_str():
    assert RlpEncoder.encode('0x1') == '01'


def test_encoding_integers():
    assert RlpEncoder.encode(0) == '80'
    assert RlpEncoder.encode(1024) == '820400'


def test_encoding_invalid_type():
    with pytest.raises(ValueError, match='invalid type'):
        RlpEncoder.encode(1.5)
