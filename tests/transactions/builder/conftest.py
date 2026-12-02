import pytest


@pytest.fixture
def passphrase():
    """Passphrase used for tests"""

    return 'found lobster oblige describe ready addict body brave live vacuum display salute lizard combine gift resemble race senior quality reunion proud tell adjust angle'  # noqa: E501


@pytest.fixture
def second_passphrase():
    """Second Passphrase used for tests"""

    return 'gold favorite math anchor detect march purpose such sausage crucial reform novel connect misery update episode invite salute barely garbage exclude winner visa cruise'  # noqa: E501


@pytest.fixture
def validator_public_key():
    """BLS Public used for validator tests"""

    return '30954f46d6097a1d314e900e66e11e0dad0a57cd03e04ec99f0dedd1c765dcb11e6d7fa02e22cf40f9ee23d9cc1c0624'  # noqa: E501


@pytest.fixture
def validator_passphrase():
    """BIP39 mnemonic used for BLS validator key derivation"""

    return 'bless organ december boring ill obvious unaware dinosaur broccoli build hamster rebuild skin airport stay entry denial agent october thought duck trouble decorate way'  # noqa: E501


@pytest.fixture
def username():
    """Username used for tests"""

    return 'fixture'


@pytest.fixture
def address():
    """Address used for tests"""

    return '0x6F0182a0cc707b055322CcF6d4CB6a5Aff1aEb22'
