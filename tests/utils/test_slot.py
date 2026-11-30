from datetime import datetime, timezone

from crypto.utils.slot import get_epoch, get_time


def test_get_epoch():
    result = get_epoch()
    assert isinstance(result, datetime)


def test_get_time():
    result = get_time()
    assert isinstance(result, int)


def test_get_time_returns_seconds_since_epoch_in_utc():
    def seconds_since_epoch():
        now = datetime.now(timezone.utc).replace(tzinfo=None)
        return int((now - get_epoch()).total_seconds())

    before = seconds_since_epoch()
    result = get_time()
    after = seconds_since_epoch()

    assert before <= result <= after
