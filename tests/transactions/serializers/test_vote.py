from crypto.transactions.serializer import Serializer


def test_serializer(transaction_type_3):
    result = Serializer(transaction_type_3).serialize(False, True)
    assert result == transaction_type_3['serialized']


def test_serializer_unvote(transaction_type_3):
    transaction = dict(transaction_type_3)
    transaction['asset'] = {
        'votes': ['-022cca9529ec97a772156c152a00aad155ee6708243e65c9d211a589cb5d43234d']
    }

    result = Serializer(transaction).serialize(True, True)

    # vote count (01) followed by the unvote flag (00) and the public key
    assert result.endswith('0100022cca9529ec97a772156c152a00aad155ee6708243e65c9d211a589cb5d43234d')
