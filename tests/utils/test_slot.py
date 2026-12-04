from datetime import datetime

from crypto.configuration.network import Network
from crypto.networks.testnet import Testnet
from crypto.utils.slot import Slot


class NetworkWithoutTimezone(Testnet):
    def epoch(self):
        return '2017-03-21T13:00:00'


def test_get_epoch():
    result = Slot.epoch()
    assert isinstance(result, int)


def test_get_time():
    result = Slot.time()
    assert isinstance(result, int)


def test_get_epoch_without_timezone_designator():
    Network.set_network(NetworkWithoutTimezone())

    try:
        assert Slot.epoch() == int(datetime(2017, 3, 21, 13).timestamp())
    finally:
        Network.set_network(Testnet())
