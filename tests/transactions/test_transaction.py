from crypto.identity.private_key import PrivateKey
from crypto.transactions.deserializer import Deserializer
from crypto.transactions.types.abstract_transaction import AbstractTransaction
from crypto.transactions.types.transfer import Transfer


def test_compute_id_of_transaction(load_transaction_fixture):
    serialized = load_transaction_fixture('transactions/transfer')['serialized']
    transaction = Deserializer.new(serialized).deserialize()
    assert len(transaction.get_id()) == 64


def test_sign_transaction_with_passphrase(load_transaction_fixture):
    private_key = PrivateKey.from_passphrase('this is a top secret passphrase')
    serialized = load_transaction_fixture('transactions/transfer')['serialized']
    transaction = Deserializer.new(serialized).deserialize()

    transaction.data['v'] = ''
    transaction.data['r'] = ''
    transaction.data['s'] = ''

    assert 'v' not in transaction.data or transaction.data['v'] == ''
    assert 'r' not in transaction.data or transaction.data['r'] == ''
    assert 's' not in transaction.data or transaction.data['s'] == ''

    transaction.sign(private_key)

    assert transaction.data['v'] != ''
    assert transaction.data['r'] != ''
    assert transaction.data['s'] != ''


def test_verify_transaction(load_transaction_fixture):
    serialized = load_transaction_fixture('transactions/transfer')['serialized']
    transaction = Deserializer.new(serialized).deserialize()
    assert transaction.verify()


def test_transaction_to_array(load_transaction_fixture):
    serialized = load_transaction_fixture('transactions/transfer')['serialized']
    transaction = Deserializer.new(serialized).deserialize()
    actual = transaction.to_dict()
    assert isinstance(actual, dict)


def test_transaction_to_json(load_transaction_fixture):
    serialized = load_transaction_fixture('transactions/transfer')['serialized']
    transaction = Deserializer.new(serialized).deserialize()
    actual = transaction.to_json()
    assert isinstance(actual, str)


def test_base_transaction_has_no_payload():
    transaction = AbstractTransaction({'data': '0x1234'})

    assert transaction.get_payload() == ''
    assert transaction.data['data'] == ''


def test_unsigned_transaction_cannot_be_verified(load_transaction_fixture):
    fixture = load_transaction_fixture('transactions/transfer')
    data = {key: value for key, value in fixture['data'].items() if key not in ['r', 's']}
    transaction = Transfer(data)

    assert transaction.recover_sender() is False
    assert transaction.verify() is False


def test_transaction_without_sender_public_key_cannot_be_verified(load_transaction_fixture):
    fixture = load_transaction_fixture('transactions/transfer')
    data = {key: value for key, value in fixture['data'].items() if key != 'senderPublicKey'}

    assert Transfer(data).verify() is False
