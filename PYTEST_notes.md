# Pytest — Python Testing Framework

## 1. What is pytest?
- Pytest is a Python framework used to write and execute automated tests.
- It helps verify whether functions produce expected results.
- It catches bugs by comparing actual and expected outputs.

## 2. Installation
```bash
pip install pytest
pytest --version
```

## 3. Basic test structure
- Test files should be named `test_*.py` or `*_test.py`.
- Test functions should start with `test_`.

```python
from calculator import add

def test_add():
    assert add(2, 3) == 5
```

## 4. assert statement
- Checks whether a condition is True.
- If True, the test passes.
- If False, the test fails with an AssertionError.

```python
assert add(2, 3) == 5
```

## 5. Running tests
```bash
pytest       # Run all discovered tests
pytest -v    # Verbose output (shows individual test names)
```

- PASSED: Test succeeded.
- FAILED: Test failed.
- The percentage in verbose output indicates test execution progress, NOT code coverage.

## 6. Testing exceptions
- Use `raise` to deliberately raise an exception.
- Use `pytest.raises()` to verify that the expected exception occurs.

```python
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)
```

## 7. Parameterized testing
- `@pytest.mark.parametrize` allows the same test function to run with multiple input combinations.
- Each parameter combination is counted as a separate test case.

```python
import pytest

@pytest.mark.parametrize("a,b,expected", [
    (10, 2, 5),
    (20, 4, 5),
    (9, 3, 3),
    (7, 2, 3.5),
    (0, 5, 0)
])
def test_divide(a, b, expected):
    assert divide(a, b) == expected
```

## 8. Important concepts
- One test function can contain multiple assertions.
- Pytest counts test functions as separate tests, but parameterization creates separate test cases.
- Tests should cover normal inputs, edge cases and expected errors.
- A passing test only verifies the particular behaviour tested; it does not guarantee that the entire program is bug-free.

## 9. Useful Python operators
- `/` : Normal division (returns a floating-point result).
- `//` : Floor division (rounds down towards negative infinity).

Examples:
```python
7 / 2    # 3.5
7 // 2   # 3
-7 // 2  # -4
```