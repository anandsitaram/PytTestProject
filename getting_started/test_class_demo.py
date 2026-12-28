import pytest


class TestThird:


    def test_string_comparison(self):
        assert "Anand" == "Anand"
        assert  "an" in "anand"
        print("The string comparison")

    def test_reverse_string(self):
        assert "Anand"[::-1] == "dnanA"
        print("The reverse string")

    def test_arrays(self):
        users ={"Karthik":30,"BS":45,"Ramesh":45}
        users1 ={"Karthik":30,"BS":45,"Ramesh":45}
        assert users == users1
        users1["Karthik"]=56
        assert users == users1
        assert users["BS"] == 45
        print("The test arrays")

    def test_string(self):
        name="anand"
        assert name == "anand"
        assert name.upper() == "ANAND"
        assert name.startswith("an")
        assert name.endswith("and")
        print("The test string")

    def test_float(self):
        result=0.2
        assert pytest.approx(result) == 0.2
        result=result=0.1
        assert pytest.approx(result) == 0.3
        print("The test float")
