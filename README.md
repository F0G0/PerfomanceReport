Проект для генерации отчётов об успеваемости на основе CSV. По умолчанию доступен отчёт `student-performance`, считающий средний балл по каждому студенту.

Пример запуска:
```bash
python main.py --files students1.csv students2.csv --report student-performance
```

Как добавить новый отчёт:
1) Создайте класс в `report/`, унаследованный от `report.base_class.Report`, задайте уникальное поле `name` и реализуйте `generate(rows) -> ReportResult` (верните `{"headers": [...], "rows": [[...], ...]}`).
2) Зарегистрируйте его в `main.register_reports()` через `registry.register(YourReport())`.
3) Запустите: `python main.py --files ... --report <name>`.

Тесты и окружение:
- Установить зависимости: `pip install -r requirements.txt`.
- Запуск тестов: `pytest`.

