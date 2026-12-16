# Coverage Exercise: Measure and Improve C0 and C1

**Software Engineering · Hochschule Aalen · Winter 2026/27** · for the slides "03 Code Coverage: C0 und C1 berechnen"

German version: [README.de.md](README.de.md)

## Goal

Write tests until the code in `src/` reaches **at least 85%** with branch measurement. You measure with pytest-cov,
as in the lecture. The examples from the slides are in [`code_examples/coverage/`](code_examples/coverage/).

## Setup

All you need is [uv](https://docs.astral.sh/uv/). uv installs the rest on the first run: Python 3.14 (from
`.python-version`) and pytest with pytest-cov (group `dev` in `pyproject.toml`).

```bash
uv sync
uv run pytest
```

## The exercise

`src/coverage_improvement_exercise/` contains two modules:

- **`discount.py`**, function `calculate_discount()`: a discount from membership and coupon code, with several
  `if`/`elif` chains and a cap at 50%.
- **`sales.py`**, function `analyze_sales_data()`: sales data analysis with nested loops, several `continue`
  statements and filters.

The starter tests in `tests/` reach 54% in total (`discount.py` 41%, `sales.py` 61%).

### Measuring

The commands from slide 31, here with `--cov=src`, so that pytest-cov measures only the production code, not the
tests.

```bash
uv run pytest --cov=src --cov-report=term-missing
uv run pytest --cov=src --cov-branch --cov-report=term-missing
```

The first command measures C0 only, the second C0 and C1. The exercise counts the second. Read the report as on
slide 32: `Miss` is the number of statements that never ran, `BrPart` the decisions where only one outcome ran.
`Cover` combines statements and branches. `Missing` lists lines (`31`) and missing edges (`5->7`).

Every run with `--cov` also writes an HTML report (set in `pyproject.toml`). Open `htmlcov/index.html` in your
browser: lines that never ran are red, decisions with only one outcome covered are yellow. Click the "run" button at
the top (or press r) to show the lines that ran in green as well. Lines that are not statements, such as comments
and docstrings, always stay uncoloured.

### How to proceed

Follow the five steps from slide 34:

1. **List the decisions:** every `if`, `elif`, `for` and `while`.
2. **Produce both outcomes:** one test for True, one for False.
3. **Check loops:** 0, 1 and many iterations, and every `continue`.
4. **All return paths:** early returns and exceptions. Test an exception with `pytest.raises`.
5. **Measure again:** read the report, close the gaps.

Every red line is a question (slide 39): Is a test missing? Is the code superfluous? Is something missing in the
requirements? If no input can reach a line, do not change the code. Explain why in a comment in your test file.

Remember slide 35: 100% does not mean bug-free. Every test checks its result with `assert`; a call alone does not
count.

A test for an exception looks like this:

```python
import pytest

from coverage_improvement_exercise.discount import calculate_discount


def test_negative_amount_raises_valueerror():
    with pytest.raises(ValueError):
        calculate_discount(-100, False, None)
```

### Hints

**`calculate_discount()`:** Test every coupon code (`SAVE20`, `SAVE10`, anything starting with `VIP`, `LOYALTY`,
an unknown code), each for members and non-members, and invalid amounts.

**`analyze_sales_data()`:** Test every `continue` path, all three customer types (wholesale, premium, regular),
both filters (`min_quantity`, `category_filter`), missing or invalid products and the revenue thresholds 100 and
1000. Also check whether a category is created or extended.

## Rules

- Do not change anything in `src/`; only write tests in `tests/test_discount.py` and `tests/test_sales.py`.
- All tests must pass. Coverage alone is not enough.
- Every test has a meaningful assertion and a name that says what it checks, for example
  `test_wholesale_customer_gets_15_percent()` instead of `test_1()`.

## CI

Every push to `main` and every pull request runs `.github/workflows/ci.yml`, as on slide 33:

```yaml
- name: Tests mit Coverage
  run: uv run pytest --cov=src --cov-branch --cov-report=term-missing --cov-fail-under=85
```

If the combined value is below 85%, the job fails. You are done when all tests pass and the CI shows a green check.

## Files

```text
coverage-improvement-exercise/
├── src/coverage_improvement_exercise/
│   ├── discount.py            discount calculation (do not change)
│   └── sales.py               sales analysis (do not change)
├── tests/
│   ├── test_discount.py       your tests for discount.py
│   └── test_sales.py          your tests for sales.py
├── code_examples/coverage/    all examples from the slides, with their own README (German)
├── .github/workflows/ci.yml   CI with a coverage threshold
├── pyproject.toml             project, test tools in the group dev
└── uv.lock                    exact versions
```

## Documentation

- [pytest-cov](https://pytest-cov.readthedocs.io/)
- [coverage.py](https://coverage.readthedocs.io/)
- [uv](https://docs.astral.sh/uv/)
