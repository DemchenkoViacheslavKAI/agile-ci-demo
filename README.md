# agile-ci-demo

Навчальний проєкт до лабораторної роботи №4 («Тестування та інтеграція у гнучких технологіях»).

- `math_module.py` — модуль, що тестується (факторіал, парність, простота числа);
- `tests/test_math_module.py` — юніт-тести pytest;
- `.github/workflows/ci.yml` — конвеєр GitHub Actions (запускає pytest при кожному push / pull request).

Запуск локально:

    pip install -r requirements.txt
    pytest -v --cov=math_module --cov-report=term-missing
