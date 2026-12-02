import pytest

from crypto.utils.transaction_utils import TransactionUtils


def test_to_buffer_pads_an_odd_length_address():
    transaction = {'gasPrice': 5, 'gasLimit': 21000, 'nonce': 1, 'value': 1}

    padded = TransactionUtils.to_buffer({**transaction, 'to': '0x0abc'})

    assert TransactionUtils.to_buffer({**transaction, 'to': '0xabc'}) == padded


def test_to_be_array():
    assert TransactionUtils.to_be_array(0) == b''
    assert TransactionUtils.to_be_array(256) == b'\x01\x00'
    assert TransactionUtils.to_be_array(b'\x01\x02') == b'\x01\x02'


def test_to_be_array_with_unsupported_type():
    with pytest.raises(TypeError, match='Unsupported type for to_be_array'):
        TransactionUtils.to_be_array('1')
