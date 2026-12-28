import pytest

@pytest.fixture
def users():
   return {"name":"anand","age":25,"work":"engineer"}


def test_userName(users):
    assert users["name"] == "anand"
    print("The test user name")

def test_age(users):
    assert users["age"] == 25
    print("The test age")

def test_work(users):
    assert users["work"] == "engineer"
    print("The test work")