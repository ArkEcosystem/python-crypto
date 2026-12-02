import hashlib
from binascii import hexlify, unhexlify

import pytest

from crypto.identity.private_key import PrivateKey
from crypto.identity.public_key import PublicKey
from crypto.schnorr import schnorr

PASSPHRASE = 'this is a top secret passphrase'
MESSAGE = hashlib.sha256(b'message').digest()


def _secret():
    return unhexlify(PrivateKey.from_passphrase(PASSPHRASE).to_hex())


def _public_key():
    return unhexlify(PublicKey.from_passphrase(PASSPHRASE))


def test_y_from_x_not_on_curve():
    assert schnorr.y_from_x(5) is None


def test_point_from_encoded_not_on_curve():
    with pytest.raises(ValueError, match='Point not on ``secp256k1`` curve'):
        schnorr.point_from_encoded(b'\x02' + schnorr.bytes_from_int(5))


def test_point_without_coordinates():
    assert schnorr.Point() == [0, None]


def test_point_decode_encode():
    public_key = _public_key()
    assert schnorr.Point.decode(public_key).encode() == public_key


def test_point_multiply_by_non_int():
    with pytest.raises(TypeError, match="'2' should be an int"):
        schnorr.G * '2'


def test_point_add_non_list():
    with pytest.raises(TypeError, match="'2' should be a 2-int-length list"):
        schnorr.G + 2


def test_point_add_none():
    assert schnorr.point_add(None, schnorr.G) == schnorr.G
    assert schnorr.point_add(schnorr.G, None) == schnorr.G


def test_point_add_inverse_points():
    inverse = [schnorr.G.x, -schnorr.G.y % schnorr.p]

    with pytest.raises(ValueError, match='One of the point is not on the curve'):
        schnorr.point_add(schnorr.G, inverse)


def test_sign_and_verify():
    signature = schnorr.bcrypto410_sign(MESSAGE, _secret())

    assert schnorr.bcrypto410_verify(MESSAGE, _public_key(), signature) is True


def test_b410_schnorr_verify():
    signature = schnorr.bcrypto410_sign(hashlib.sha256(b'message').digest(), _secret())

    assert schnorr.b410_schnorr_verify(
        b'message',
        PublicKey.from_passphrase(PASSPHRASE),
        hexlify(signature),
    ) is True


def test_sign_invalid_message_length():
    with pytest.raises(ValueError, match='The message must be a 32-byte array.'):
        schnorr.bcrypto410_sign(b'message', _secret())


def test_sign_invalid_secret_key():
    with pytest.raises(ValueError, match='The secret key must be an integer in the range 1..n-1.'):
        schnorr.bcrypto410_sign(MESSAGE, schnorr.bytes_from_int(0))

    with pytest.raises(ValueError, match='The secret key must be an integer in the range 1..n-1.'):
        schnorr.bcrypto410_sign(MESSAGE, schnorr.bytes_from_int(schnorr.n))


def test_sign_zero_nonce(monkeypatch):
    monkeypatch.setattr(schnorr, 'hash_sha256', lambda b: schnorr.bytes_from_int(schnorr.n))

    with pytest.raises(RuntimeError, match='This happens only with negligible probability.'):
        schnorr.bcrypto410_sign(MESSAGE, _secret())


def test_verify_invalid_message_length():
    signature = schnorr.bcrypto410_sign(MESSAGE, _secret())

    with pytest.raises(ValueError, match='The message must be a 32-byte array.'):
        schnorr.bcrypto410_verify(b'message', _public_key(), signature)


def test_verify_invalid_signature_length():
    with pytest.raises(ValueError, match='The signature must be a 64-byte array.'):
        schnorr.bcrypto410_verify(MESSAGE, _public_key(), b'signature')


def test_verify_signature_out_of_range():
    signature = schnorr.bytes_from_int(schnorr.p) + schnorr.bytes_from_int(1)
    assert schnorr.bcrypto410_verify(MESSAGE, _public_key(), signature) is False

    signature = schnorr.bytes_from_int(1) + schnorr.bytes_from_int(schnorr.n)
    assert schnorr.bcrypto410_verify(MESSAGE, _public_key(), signature) is False


def test_verify_wrong_message():
    signature = schnorr.bcrypto410_sign(MESSAGE, _secret())
    other_message = hashlib.sha256(b'other message').digest()

    assert schnorr.bcrypto410_verify(other_message, _public_key(), signature) is False


def test_hash_sha256_with_str():
    assert schnorr.hash_sha256('message') == schnorr.hash_sha256(b'message')
