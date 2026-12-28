# Pytest Commands

## Run all tests

```powershell
pytest
```

## Set verbosity

```powershell
pytest -v
pytest -vv
```

## Run a specific test file

```powershell
pytest test_class_demo.py
```

## Run a specific test class

```powershell
pytest test_class_demo.py::TestThird
```

## Run a specific test method

```powershell
pytest test_class_demo.py::TestThird::test_arrays
```

## Run tests matching a keyword

```powershell
pytest -k "arrays"
```

## Combine class selection, verbosity, and keyword filtering

```powershell
pytest -vv test_class_demo.py::TestThird -k "arrays"
```

## Show print output

```powershell
pytest -s
pytest -s -v test_class_demo.py::TestThird
```

## Stop on the first failure

```powershell
pytest -x
```

## Show only failures and summary

```powershell
pytest -q
```

## Run the last failed tests

```powershell
pytest --lf
```

## Collect tests without executing them

```powershell
pytest --collect-only
```

## Generate a JUnit XML report

```powershell
pytest --junitxml=report.xml
```

## Run pytest from the virtual environment

```powershell
.venv\Scripts\pytest.exe
```
