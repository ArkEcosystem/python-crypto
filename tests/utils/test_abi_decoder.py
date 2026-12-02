import pytest

from crypto.enums.contract_abi_type import ContractAbiType
from crypto.utils.abi_decoder import AbiDecoder
from crypto.utils.abi_encoder import AbiEncoder


def test_decode_vote_payload():
    decoder = AbiDecoder()
    function_name = 'vote'
    args = ['0x512F366D524157BcF734546eB29a6d687B762255']
    data = '0x6dd7d8ea000000000000000000000000512f366d524157bcf734546eb29a6d687b762255'

    decoded_data = decoder.decode_function_data(data)

    assert decoded_data == {
        'functionName': function_name,
        'args': args,
    }


def test_decode_token_transfer():
    decoder = AbiDecoder(ContractAbiType.TOKEN)
    data = (
        '0xa9059cbb'
        '000000000000000000000000c3bbe9b1cee1ff85ad72b87414b0e9b7f2366763'
        '00000000000000000000000000000000000000000000000000000000000003e8'
    )
    decoded = decoder.decode_function_data(data)
    assert decoded['functionName'] == 'transfer'
    assert decoded['args'] == [
        '0xC3bBE9B1CeE1ff85Ad72b87414B0E9B7F2366763',
        1000,
    ]


def _decoder(inputs):
    decoder = AbiDecoder()
    decoder.abi = [{'type': 'function', 'name': 'f', 'inputs': inputs}]

    return decoder


def _encoder(inputs):
    encoder = AbiEncoder()
    encoder.abi = [{'type': 'function', 'name': 'f', 'inputs': inputs}]

    return encoder


def test_decode_with_unknown_function_selector():
    with pytest.raises(Exception, match='Function selector not found in ABI: 12345678'):
        AbiDecoder().decode_function_data('0x12345678')


def test_decode_without_data():
    with pytest.raises(Exception, match='No data to decode'):
        AbiDecoder().decode_abi_parameters([{'name': 'a', 'type': 'uint256'}], '')


def test_decode_the_same_array_function_twice():
    decoder = AbiDecoder(ContractAbiType.MULTIPAYMENT)
    data = AbiEncoder(ContractAbiType.MULTIPAYMENT).encode_function_call(
        'pay',
        [['0xC3bBE9B1CeE1ff85Ad72b87414B0E9B7F2366763'], [5]],
    )

    assert decoder.decode_function_data(data) == decoder.decode_function_data(data)
    assert decoder.abi[0]['inputs'][0]['type'] == 'address[]'


@pytest.mark.parametrize('inputs, args', [
    (
        [{'name': 'a', 'type': 'bool'}, {'name': 'b', 'type': 'bool'}],
        [True, False],
    ),
    (
        [{'name': 'a', 'type': 'bytes2'}, {'name': 'b', 'type': 'int256'}],
        ['0xabcd', -1],
    ),
    (
        [{'name': 'a', 'type': 'bytes'}, {'name': 'b', 'type': 'string'}],
        ['0xdeadbeef', 'héllo'],
    ),
    (
        [{'name': 'a', 'type': 'uint256[2]'}, {'name': 'b', 'type': 'uint256'}],
        [[1, 2], 3],
    ),
    (
        [
            {
                'name': 'a',
                'type': 'tuple',
                'components': [
                    {'name': 'owner', 'type': 'address'},
                    {'name': 'amount', 'type': 'uint256'},
                ],
            },
            {'name': 'b', 'type': 'uint256'},
        ],
        [{'owner': '0xC3bBE9B1CeE1ff85Ad72b87414B0E9B7F2366763', 'amount': 5}, 3],
    ),
])
def test_decode_round_trip(inputs, args):
    data = _encoder(inputs).encode_function_call('f', args)

    assert _decoder(inputs).decode_function_data(data) == {'functionName': 'f', 'args': args}


def test_decode_unsupported_type():
    with pytest.raises(Exception, match='Unsupported type: fixed128x18'):
        AbiDecoder().decode_parameter(bytes(32), 0, {'name': 'a', 'type': 'fixed128x18'})
