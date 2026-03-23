import pytest
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient


def get_token(user):
    token, _ = Token.objects.get_or_create(user=user)
    return token


@pytest.fixture
def client():
    return APIClient()


@pytest.fixture
def user(db):
    return User.objects.create_user(username="testuser", password="pass")


@pytest.fixture
def auth_client(client, user):
    token = get_token(user=user)
    client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
    return client
