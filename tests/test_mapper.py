import pytest
from api_integration.mapper import map_user
from api_integration.models import SourceUser, TargetUser,Address,Company

def test_map_user_success():
    source_user = SourceUser(
        id=1,
        name="John",
        username="Araft",
        email="john@gmail.com",
        address=Address(
            city="London",
            street="Baker Street"
        ),
        company=Company(name="Dedlyparkurkiller")
    )
    result = map_user(source_user)

    assert result.user_id == 1
    assert result.title == "John"
    assert result.body == "john@gmail.com | London | Dedlyparkurkiller"