from crypto.constants import HTLC_LOCK_EXPIRATION_TYPE, TRANSACTION_TYPE_GROUP


def test_transaction_type_group_to_int():
    assert int(TRANSACTION_TYPE_GROUP.TEST) == 0
    assert int(TRANSACTION_TYPE_GROUP.CORE) == 1
    assert int(TRANSACTION_TYPE_GROUP.RESERVED) == 1000


def test_htlc_lock_expiration_type_to_str():
    assert str(HTLC_LOCK_EXPIRATION_TYPE.EPOCH_TIMESTAMP) == '1'
    assert str(HTLC_LOCK_EXPIRATION_TYPE.BLOCK_HEIGHT) == '2'
