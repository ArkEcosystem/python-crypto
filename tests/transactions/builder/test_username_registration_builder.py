import re

import pytest

from crypto.exceptions import InvalidUsernameException
from crypto.transactions.builder.username_registration_builder import UsernameRegistrationBuilder

def test_username_registration_transaction(passphrase, username, load_transaction_fixture):
    fixture = load_transaction_fixture('transactions/username-registration')

    builder = (
        UsernameRegistrationBuilder
            .new()
            .gas_price(fixture['data']['gasPrice'])
            .gas_limit(fixture['data']['gasLimit'])
            .nonce(fixture['data']['nonce'])
            .username(username)
            .sign(passphrase)
    )

    assert builder.transaction.serialize().hex() == fixture['serialized']
    assert builder.transaction.data['hash'] == fixture['data']['hash']
    assert builder.verify()

def test_it_accepts_valid_usernames():
    try:
        UsernameRegistrationBuilder.is_valid_username('john')
        UsernameRegistrationBuilder.is_valid_username('john123')
        UsernameRegistrationBuilder.is_valid_username('john_doe')
        UsernameRegistrationBuilder.is_valid_username('a')
        UsernameRegistrationBuilder.is_valid_username('abcdefghijklmnopqrst')
        UsernameRegistrationBuilder.is_valid_username('user_123_name')
    except InvalidUsernameException as e:
        raise Exception(f'Valid username threw an exception: {e}')


@pytest.mark.parametrize('username', ['', 'abcdefghijklmnopqrstu'])
def test_it_rejects_usernames_with_invalid_length(username):
    message = f'Username must be between 1 and 20 characters long. Got {len(username)} characters.'

    with pytest.raises(InvalidUsernameException, match=re.escape(message)):
        UsernameRegistrationBuilder.is_valid_username(username)


@pytest.mark.parametrize('username', ['John', 'john@doe', 'john doe', 'jöhn'])
def test_it_rejects_usernames_with_invalid_characters(username):
    message = 'Username can only contain lowercase letters, numbers and underscores.'

    with pytest.raises(InvalidUsernameException, match=re.escape(message)):
        UsernameRegistrationBuilder.is_valid_username(username)


@pytest.mark.parametrize('username', ['_john', 'john_', '_john_'])
def test_it_rejects_usernames_starting_or_ending_with_underscore(username):
    message = 'Username cannot start or end with an underscore.'

    with pytest.raises(InvalidUsernameException, match=re.escape(message)):
        UsernameRegistrationBuilder.is_valid_username(username)


@pytest.mark.parametrize('username', ['john__doe', 'john___doe', 'john__doe__smith'])
def test_it_rejects_usernames_with_consecutive_underscores(username):
    message = 'Username cannot contain consecutive underscores.'

    with pytest.raises(InvalidUsernameException, match=re.escape(message)):
        UsernameRegistrationBuilder.is_valid_username(username)
