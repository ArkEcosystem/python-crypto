import pytest

from crypto.enums.contract_abi_type import ContractAbiType
from crypto.enums.contract_addresses import ContractAddresses
from crypto.transactions.builder.evm_call_builder import EvmCallBuilder
from crypto.transactions.deserializer import Deserializer
from crypto.transactions.types.evm_call import EvmCall
from crypto.transactions.types.multipayment import Multipayment
from crypto.transactions.types.transfer import Transfer
from crypto.transactions.types.unvote import Unvote
from crypto.transactions.types.username_registration import UsernameRegistration
from crypto.transactions.types.username_resignation import UsernameResignation
from crypto.transactions.types.validator_registration import ValidatorRegistration
from crypto.transactions.types.validator_resignation import ValidatorResignation
from crypto.transactions.types.validator_update import ValidatorUpdate
from crypto.transactions.types.vote import Vote
from crypto.utils.abi_encoder import AbiEncoder
from crypto.utils.rlp_encoder import RlpEncoder


def assert_deserialized(fixture, keys):
    deserializer = Deserializer.new(fixture['serialized'])
    transaction = deserializer.deserialize()
    for key in keys:
        if key in ['gasPrice', 'gasLimit']:
            assert transaction.data[key] == int(fixture['data'][key]), f'Mismatch in {key}'
        else:
            assert transaction.data[key] == fixture['data'][key], f'Mismatch in {key}'
    assert transaction.serialize().hex() == fixture['serialized']
    assert transaction.verify()
    return transaction


def test_deserialize_transfer(load_transaction_fixture):
    fixture = load_transaction_fixture('transactions/transfer')
    transaction = assert_deserialized(
        fixture,
        ['hash', 'nonce', 'gasPrice', 'gasLimit', 'value', 'v', 'r', 's'],
    )

    assert isinstance(transaction, Transfer)
    assert transaction.data['value'] == '100000000'


def test_deserialize_vote(load_transaction_fixture):
    fixture = load_transaction_fixture('transactions/vote')
    transaction = assert_deserialized(
        fixture,
        ['hash', 'nonce', 'gasPrice', 'gasLimit', 'v', 'r', 's'],
    )

    assert isinstance(transaction, Vote)
    assert transaction.data['vote'].lower() == '0xc3bbe9b1cee1ff85ad72b87414b0e9b7f2366763'
    assert transaction.data['hash'] == fixture['data']['hash']


def test_deserialize_unvote(load_transaction_fixture):
    fixture = load_transaction_fixture('transactions/unvote')
    transaction = assert_deserialized(
        fixture,
        ['hash', 'nonce', 'gasPrice', 'gasLimit', 'v', 'r', 's'],
    )

    assert isinstance(transaction, Unvote)


def test_deserialize_validator_registration(load_transaction_fixture):
    fixture = load_transaction_fixture('transactions/validator-registration')
    transaction = assert_deserialized(
        fixture,
        ['hash', 'nonce', 'gasPrice', 'gasLimit', 'value', 'v', 'r', 's'],
    )

    assert isinstance(transaction, ValidatorRegistration)
    assert transaction.data['value'] == '250000000000000000000'


def test_deserialize_validator_resignation(load_transaction_fixture):
    fixture = load_transaction_fixture('transactions/validator-resignation')
    transaction = assert_deserialized(
        fixture,
        ['hash', 'nonce', 'gasPrice', 'gasLimit', 'v', 'r', 's'],
    )

    assert isinstance(transaction, ValidatorResignation)


def test_deserialize_username_registration(load_transaction_fixture):
    fixture = load_transaction_fixture('transactions/username-registration')
    transaction = assert_deserialized(
        fixture,
        ['hash', 'nonce', 'gasPrice', 'gasLimit', 'v', 'r', 's'],
    )

    assert isinstance(transaction, UsernameRegistration)


def test_deserialize_username_resignation(load_transaction_fixture):
    fixture = load_transaction_fixture('transactions/username-resignation')
    transaction = assert_deserialized(
        fixture,
        ['hash', 'nonce', 'gasPrice', 'gasLimit', 'v', 'r', 's'],
    )

    assert isinstance(transaction, UsernameResignation)


def test_deserialize_multipayment(load_transaction_fixture):
    fixture = load_transaction_fixture('transactions/multipayment')
    transaction = assert_deserialized(
        fixture,
        ['hash', 'nonce', 'gasPrice', 'gasLimit', 'value', 'v', 'r', 's'],
    )

    assert isinstance(transaction, Multipayment)


def test_parse_number():
    assert Deserializer._Deserializer__parse_number('0x01') == 1
    assert Deserializer._Deserializer__parse_number('0x0100') == 256
    assert Deserializer._Deserializer__parse_number('0x010000') == 65536
    assert Deserializer._Deserializer__parse_number('0x') == 0


def test_parse_hex():
    assert Deserializer._Deserializer__parse_hex('0x01') == '01'
    assert Deserializer._Deserializer__parse_hex('0x0100') == '0100'
    assert Deserializer._Deserializer__parse_hex('0x010000') == '010000'
    assert Deserializer._Deserializer__parse_hex('0x') == ''
    assert (
        Deserializer._Deserializer__parse_hex('0x52B7D2DCC80CD2E4000000')
        == '52B7D2DCC80CD2E4000000'
    )


def test_parse_big_number():
    assert Deserializer._Deserializer__parse_big_number('0x01') == '1'
    assert Deserializer._Deserializer__parse_big_number('0x0100') == '256'
    assert Deserializer._Deserializer__parse_big_number('0x010000') == '65536'
    assert Deserializer._Deserializer__parse_big_number('0x') == '0'
    assert (
        Deserializer._Deserializer__parse_big_number('0x52B7D2DCC80CD2E4000000')
        == '100000000000000000000000000'
    )


def test_parse_address():
    assert (
        Deserializer._Deserializer__parse_address('0x52B7D2DCC80CD2E4000000')
        == '0x52B7D2DCC80CD2E4000000'
    )
    assert Deserializer._Deserializer__parse_address('0x') is None


def test_deserialize_validator_update(load_transaction_fixture):
    fixture = load_transaction_fixture('transactions/validator-update')
    transaction = assert_deserialized(
        fixture,
        ['hash', 'nonce', 'gasPrice', 'gasLimit', 'v', 'r', 's'],
    )

    assert isinstance(transaction, ValidatorUpdate)
    assert transaction.data['validatorPublicKey'] == fixture['data']['validatorPublicKey']
    assert transaction.data['validatorProof'] == fixture['data']['validatorProof']


def test_deserialize_evm_call(load_transaction_fixture):
    fixture = load_transaction_fixture('transactions/token-transfer')
    transaction = assert_deserialized(
        fixture,
        ['hash', 'nonce', 'gasPrice', 'gasLimit', 'value', 'v', 'r', 's'],
    )

    assert isinstance(transaction, EvmCall)


@pytest.mark.parametrize('abi_type, contract_address, function_name, args', [
    (ContractAbiType.CONSENSUS, ContractAddresses.CONSENSUS, 'isValidatorRegistered', [
        '0xC3bBE9B1CeE1ff85Ad72b87414B0E9B7F2366763',
    ]),
    (ContractAbiType.USERNAMES, ContractAddresses.USERNAMES, 'isUsernameValid', ['john']),
])
def test_deserialize_other_contract_calls_as_evm_call(
    passphrase,
    abi_type,
    contract_address,
    function_name,
    args,
):
    payload = AbiEncoder(abi_type).encode_function_call(function_name, args)

    builder = (
        EvmCallBuilder
        .new()
        .payload(payload)
        .to(contract_address.value)
        .sign(passphrase)
    )

    transaction = Deserializer.new(builder.transaction.serialize().hex()).deserialize()

    assert isinstance(transaction, EvmCall)
    assert transaction.data['hash'] == builder.transaction.data['hash']


def test_deserialize_unsigned_transaction():
    serialized = RlpEncoder.encode([
        b'\x01',
        b'\x05',
        (21000).to_bytes(3, 'big'),
        bytes.fromhex('6f0182a0cc707b055322ccf6d4cb6a5aff1aeb22'),
        (100).to_bytes(1, 'big'),
        b'',
    ])

    transaction = Deserializer.new(serialized).deserialize()

    assert isinstance(transaction, Transfer)
    assert transaction.data['value'] == '100'
    assert 'v' not in transaction.data
    assert 'senderPublicKey' not in transaction.data
    assert transaction.verify() is False
