import pytest

from crypto.enums.contract_abi_type import ContractAbiType
from crypto.utils.abi_encoder import AbiEncoder


def test_encode_vote_function_call():
    encoder = AbiEncoder()
    function_name = 'vote'
    args = ['0x512F366D524157BcF734546eB29a6d687B762255']
    expected_encoded_data = '0x6dd7d8ea000000000000000000000000512f366d524157bcf734546eb29a6d687b762255'  # noqa: E501

    encoded_data = encoder.encode_function_call(function_name, args)

    assert encoded_data == expected_encoded_data


def test_encode_address():
    assert AbiEncoder().encode_address('0xC3bBE9B1CeE1ff85Ad72b87414B0E9B7F2366763') == {
        'dynamic': False,
        'encoded': '0x000000000000000000000000c3bbe9b1cee1ff85ad72b87414b0e9b7f2366763',
    }

    # lowercase
    assert AbiEncoder().encode_address('0xc3bbe9b1cee1ff85ad72b87414b0e9b7f2366763') == {
        'dynamic': False,
        'encoded': '0x000000000000000000000000c3bbe9b1cee1ff85ad72b87414b0e9b7f2366763',
    }


def test_encode_token_transfer():
    encoder = AbiEncoder(ContractAbiType.TOKEN)
    encoded = encoder.encode_function_call(
        'transfer',
        ['0xC3bBE9B1CeE1ff85Ad72b87414B0E9B7F2366763', 1000]
    )
    expected = (
        '0xa9059cbb'
        '000000000000000000000000c3bbe9b1cee1ff85ad72b87414b0e9b7f2366763'
        '00000000000000000000000000000000000000000000000000000000000003e8'
    )
    assert encoded == expected


ADDRESS = '0x' + '11' * 20


def _words(*words):
    return '0x' + ''.join(words)


def _uint(value):
    return '{:064x}'.format(value)


def test_encode_function_call_hex():
    encoder = AbiEncoder()

    assert encoder.encode_function_call_hex('unvote') == '0x3174b689'


def test_encode_function_data_with_function_selector():
    abi = [{'type': 'function', 'name': 'store', 'inputs': [{'name': 'value', 'type': 'uint256'}]}]

    encoded = AbiEncoder().encode_function_data({
        'abi': abi,
        'functionName': '0x6057361d',
        'args': [5],
    })

    assert encoded == '0x6057361d' + _uint(5)


def test_encode_function_data_without_function_name():
    abi = [
        {'type': 'event', 'name': 'Stored', 'inputs': []},
        {'type': 'function', 'name': 'store', 'inputs': [{'name': 'value', 'type': 'uint256'}]},
    ]

    encoded = AbiEncoder().encode_function_data({'abi': abi, 'args': [5]})

    assert encoded == '0x6057361d' + _uint(5)


def test_encode_function_data_without_function_name_and_multiple_functions():
    abi = [
        {'type': 'function', 'name': 'store', 'inputs': [{'name': 'value', 'type': 'uint256'}]},
        {'type': 'function', 'name': 'retrieve', 'inputs': []},
    ]

    message = 'Function name is not provided and ABI has multiple functions'

    with pytest.raises(Exception, match=message):
        AbiEncoder().encode_function_data({'abi': abi, 'args': []})


def test_encode_function_call_with_unknown_function():
    with pytest.raises(Exception, match='Function not found in ABI: unknown'):
        AbiEncoder().encode_function_call('unknown', [])


def test_encode_function_call_with_wrong_number_of_arguments():
    with pytest.raises(Exception, match='Function with matching arguments not found in ABI: vote'):
        AbiEncoder().encode_function_call('vote', [])


def test_encode_function_call_picks_overload_by_number_of_arguments():
    abi = [
        {'type': 'function', 'name': 'store', 'inputs': [{'name': 'value', 'type': 'uint256'}]},
        {'type': 'function', 'name': 'store', 'inputs': []},
    ]
    encoder = AbiEncoder()
    encoder.abi = abi

    assert encoder.encode_function_call('store', []) == '0x975057e7'


def test_encode_abi_parameters_with_mismatched_values():
    with pytest.raises(Exception, match='Length of parameters and values do not match'):
        AbiEncoder().encode_abi_parameters([{'name': 'value', 'type': 'uint256'}], [])


def test_encode_abi_parameters_without_parameters():
    assert AbiEncoder().encode_abi_parameters([], []) == '0x'


def test_encode_invalid_type():
    with pytest.raises(Exception, match='Invalid ABI type: fixed128x18'):
        AbiEncoder().prepare_param({'name': 'value', 'type': 'fixed128x18'}, 1)


def test_encode_invalid_address():
    with pytest.raises(Exception, match='Invalid address: 0x1234'):
        AbiEncoder().encode_address('0x1234')


def test_encode_bool():
    params = [{'name': 'a', 'type': 'bool'}, {'name': 'b', 'type': 'bool'}]

    assert AbiEncoder().encode_abi_parameters(params, [True, False]) == _words(_uint(1), _uint(0))


def test_encode_number():
    encoder = AbiEncoder()

    assert encoder.encode_number('1000', False)['encoded'] == _words(_uint(1000))
    assert encoder.encode_number(-1, True)['encoded'] == '0x' + 'f' * 64
    assert encoder.encode_number(5, True)['encoded'] == _words(_uint(5))


def test_encode_number_with_invalid_value():
    with pytest.raises(Exception, match='Invalid number value'):
        AbiEncoder().encode_number(1.5, False)


def test_encode_negative_number_as_unsigned():
    with pytest.raises(Exception, match='Negative value provided for unsigned integer type'):
        AbiEncoder().encode_number(-1, False)


def test_encode_fixed_bytes():
    params = [{'name': 'a', 'type': 'bool'}, {'name': 'b', 'type': 'bytes2'}]

    assert AbiEncoder().encode_abi_parameters(params, [True, 'abcd']) == _words(
        _uint(1),
        'abcd' + '0' * 60,
    )


def test_encode_fixed_bytes_with_wrong_size():
    with pytest.raises(Exception, match='Bytes size mismatch: expected 4, got 2'):
        AbiEncoder().encode_bytes('0xabcd', {'name': 'a', 'type': 'bytes4'})


def test_encode_string_with_multibyte_characters():
    encoded = AbiEncoder().encode_abi_parameters([{'name': 'a', 'type': 'string'}], ['héllo'])

    assert encoded == _words(_uint(32), _uint(6), '68c3a96c6c6f' + '0' * 52)


def test_encode_string_without_padding():
    encoded = AbiEncoder().encode_abi_parameters([{'name': 'a', 'type': 'string'}], ['a' * 32])

    assert encoded == _words(_uint(32), _uint(32), '61' * 32)


def test_encode_fixed_array():
    params = [{'name': 'a', 'type': 'uint256[2]'}, {'name': 'b', 'type': 'uint256'}]

    assert AbiEncoder().encode_abi_parameters(params, [[1, 2], 3]) == _words(
        _uint(1),
        _uint(2),
        _uint(3),
    )


def test_encode_fixed_array_of_dynamic_values():
    encoded = AbiEncoder().encode_abi_parameters([{'name': 'a', 'type': 'string[2]'}], [['a', 'b']])

    assert encoded == _words(
        _uint(32),
        _uint(64),
        _uint(128),
        _uint(1),
        '61' + '0' * 62,
        _uint(1),
        '62' + '0' * 62,
    )


def test_encode_dynamic_array_of_dynamic_values():
    encoded = AbiEncoder().encode_abi_parameters([{'name': 'a', 'type': 'string[]'}], [['a', 'b']])

    assert encoded == _words(
        _uint(32),
        _uint(2),
        _uint(64),
        _uint(128),
        _uint(1),
        '61' + '0' * 62,
        _uint(1),
        '62' + '0' * 62,
    )


def test_encode_array_with_invalid_value():
    with pytest.raises(Exception, match='Invalid array value'):
        AbiEncoder().prepare_param({'name': 'a', 'type': 'uint256[]'}, 1)


def test_encode_fixed_array_with_wrong_length():
    with pytest.raises(Exception, match='Array length mismatch'):
        AbiEncoder().prepare_param({'name': 'a', 'type': 'uint256[2]'}, [1])


@pytest.mark.parametrize('value', [[ADDRESS, 5], {'owner': ADDRESS, 'amount': 5}])
def test_encode_static_tuple(value):
    param = {
        'name': 'a',
        'type': 'tuple',
        'components': [
            {'name': 'owner', 'type': 'address'},
            {'name': 'amount', 'type': 'uint256'},
        ],
    }

    assert AbiEncoder().encode_abi_parameters([param], [value]) == _words(
        '0' * 24 + '11' * 20,
        _uint(5),
    )


def test_encode_dynamic_tuple():
    param = {
        'name': 'a',
        'type': 'tuple',
        'components': [
            {'name': 'name', 'type': 'string'},
            {'name': 'amount', 'type': 'uint256'},
        ],
    }

    assert AbiEncoder().encode_abi_parameters([param], [['hi', 5]]) == _words(
        _uint(32),
        _uint(64),
        _uint(5),
        _uint(2),
        '6869' + '0' * 60,
    )


@pytest.mark.parametrize('value', [[ADDRESS], {'owner': ADDRESS}])
def test_encode_tuple_with_missing_component(value):
    param = {
        'name': 'a',
        'type': 'tuple',
        'components': [
            {'name': 'owner', 'type': 'address'},
            {'name': 'amount', 'type': 'uint256'},
        ],
    }

    with pytest.raises(Exception, match='Tuple value missing component: amount'):
        AbiEncoder().prepare_param(param, value)
