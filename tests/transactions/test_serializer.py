import pytest

from crypto.transactions.serializer import Serializer
from crypto.transactions.types.transfer import Transfer
from crypto.transactions.types.unvote import Unvote
from crypto.transactions.types.validator_registration import ValidatorRegistration
from crypto.transactions.types.validator_resignation import ValidatorResignation
from crypto.transactions.types.vote import Vote


def test_transfer_serialization(load_transaction_fixture):
    fixture = load_transaction_fixture('transactions/transfer')
    transaction = Transfer(fixture['data'])
    serializer = Serializer.new(transaction)
    assert serializer.serialize().hex() == fixture['serialized']


def test_vote_serialization(load_transaction_fixture):
    fixture = load_transaction_fixture('transactions/vote')
    transaction = Vote(fixture['data'])
    serializer = Serializer.new(transaction)
    assert serializer.serialize().hex() == fixture['serialized']


def test_unvote_serialization(load_transaction_fixture):
    fixture = load_transaction_fixture('transactions/unvote')
    transaction = Unvote(fixture['data'])
    serializer = Serializer.new(transaction)
    assert serializer.serialize().hex() == fixture['serialized']


def test_validator_registration_serialization(load_transaction_fixture):
    fixture = load_transaction_fixture('transactions/validator-registration')
    transaction = ValidatorRegistration(fixture['data'])
    serializer = Serializer.new(transaction)
    assert serializer.serialize().hex() == fixture['serialized']


def test_validator_resignation_serialization(load_transaction_fixture):
    fixture = load_transaction_fixture('transactions/validator-resignation')
    transaction = ValidatorResignation(fixture['data'])
    serializer = Serializer.new(transaction)
    assert serializer.serialize().hex() == fixture['serialized']


def test_it_requires_a_transaction():
    with pytest.raises(ValueError, match='No transaction data provided'):
        Serializer(None)
