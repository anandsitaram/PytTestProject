import pytest
import time

@pytest.fixture(scope="module")
def app_launch_close():
    launch="Launch App"
    print("The app launch ",launch)
    time.sleep(2)
    yield launch

    launch="Tear Down App"

    print("The app close ",launch)