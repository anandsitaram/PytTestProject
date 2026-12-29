import pytest

import time
#scope= function,class,module,session
@pytest.fixture(scope="session")
def app_launch_closes():
    launch="Launch App"
    print("The app launch ",launch)
    time.sleep(2)
    yield launch

    launch="Tear Down App"

    print("The app close ",launch)

class TestAppClass:
    def test_case1(self,app_launch_closes):
        print("The test case 1")

    def test_case2(self,app_launch_closes):
        print("The test case 2")