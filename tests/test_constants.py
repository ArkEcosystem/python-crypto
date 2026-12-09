from crypto.constants import TRANSACTION_TYPE_GROUP


def test_transaction_type_group_to_int():
    assert int(TRANSACTION_TYPE_GROUP.TEST) == 0
    assert int(TRANSACTION_TYPE_GROUP.CORE) == 1
    assert int(TRANSACTION_TYPE_GROUP.RESERVED) == 1000
