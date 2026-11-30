from datetime import datetime, timezone

from crypto.configuration.network import get_network


def get_time():
    """Get the time difference between now and network start.

    Returns:
        int: difference in seconds
    """
    # Network epochs are naive UTC datetimes, so drop tzinfo to keep them comparable
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    network = get_network()
    seconds = int((now - network['epoch']).total_seconds())
    return seconds


def get_epoch():
    network = get_network()
    return network['epoch']
