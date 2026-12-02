from binascii import unhexlify

from crypto.transactions.serializers.base import BaseSerializer


class HtlcRefundSerializer(BaseSerializer):
    """Serializer handling timelock refund data
    """

    def serialize(self):
        lock_transaction_id = self.transaction['asset']['refund']['lockTransactionId']
        self.bytes_data += unhexlify(lock_transaction_id.encode())
        return self.bytes_data
