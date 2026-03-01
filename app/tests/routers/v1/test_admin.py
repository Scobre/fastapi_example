import pytest
import pytest_check as check
from fastapi import status

from app import helpers, schemas
from app.tests.test_main import TestClient, TestingSessionLocal, client, fake, session
from app.tests.utils.fake_model import fake_ability, fake_auth_user
