import pytest
import time
@pytest.fixture
def app_launch_close():
    launch="Launch App"
    print("The app launch ",launch)
    time.sleep(1)
    yield launch

    launch="Tear Down App"

    print("The app close ",launch)

def test_case1(app_launch_close):
    print("The test case 1")
