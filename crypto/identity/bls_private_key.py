import hashlib
import os
import sys
import unicodedata
from os.path import dirname

sys.path.append(os.path.join(dirname(dirname(__file__)), 'thirdparty/bls-signatures/python-impl'))

from schemes import BasicSchemeMPL  # noqa: E402, I100, I201


class BLSPrivateKey(object):
    def __init__(self, private_key: bytes):
        self.private_key = private_key

    def to_hex(self):
        """Returns a private key in hex format

        Returns:
            str: private key in hex format
        """
        return self.private_key.hex()

    @classmethod
    def from_passphrase(cls, passphrase: str):
        """Create PrivateKey object from a given passphrase

        Args:
            passphrase (str):

        Returns:
            PrivateKey: Private key object
        """
        mnemonic = unicodedata.normalize('NFKD', passphrase)
        if len(mnemonic.split(' ')) not in (12, 15, 18, 21, 24):
            raise ValueError('Invalid mnemonic')

        seed = hashlib.pbkdf2_hmac('sha512', mnemonic.encode(), b'mnemonic', 2048, 64)

        sk = BasicSchemeMPL.key_gen(seed)

        return cls(bytes(BasicSchemeMPL.derive_child_sk(sk, 0)))
