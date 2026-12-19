# ЛР № 8. Проверка расчёта скидки

## 1. VS Code на macOS

Откройте через File → Open Folder папку LR8, в которой лежит requirements.txt. В Terminal → New Terminal выполните:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
ruff check .
pytest -v
pip-audit -r requirements.txt
```

Используйте Python 3.13. В новом терминале повторите активацию окружения. Если VS Code подчёркивает pytest, выберите через Cmd+Shift+P → Python: Select Interpreter → .venv/bin/python. Для отчёта после установки очистите терминал командой `clear` и повторите три проверки.

## 2. Первый запуск на GitHub

Войдите на GitHub. Нажмите New repository, укажите LR8, выберите Public. Не добавляйте README, лицензию и .gitignore. Создайте репозиторий. В командах ниже замените YOUR_LOGIN на свой логин. Выполняйте их только в папке LR8, не в родительской папке с отчётом.

```sh
git init -b main
git add .github .gitignore app tests pyproject.toml requirements.txt README.md
git status
git commit -m "Расчёт скидки и три проверки CI"
git remote add origin https://github.com/tmnknkt/LR8.git
git push -u origin main
```

При запросе авторизации войдите через браузер или менеджер учётных данных Git. Не вставляйте секреты в файлы и скриншоты. На вкладке Code проверьте наличие `.github/workflows/ci.yml`. Скопируйте ссылку в отчёт. В Actions → CI откройте запуск для main. Дождитесь трёх зелёных отметок. При ошибке откройте красную задачу и разверните последний шаг. Если audit сообщает об уязвимости, обновите затронутую зависимость до исправленной точной версии, проверьте локально и повторите push. Не отключайте аудит.

## 3. Защита main

Settings → Rules → Rulesets → New ruleset → New branch ruleset. Название Protect main, Enforcement status → Active, Bypass list оставьте пустым. В Target branches → Add target выберите Include default branch (main). Включите Require a pull request before merging, Required approvals = 0. Включите Require status checks to pass → Add checks, по очереди выберите lint, tests и audit. Нажмите Create. Если названий нет, проверьте первый запуск Actions. Откройте сохранённое правило для снимков.

## 4. Первый pull request: ошибка линтера

На GitHub в main откройте app/discount.py → карандаш. В начало добавьте `import os`, затем две пустые строки перед `def`. Commit changes → Create a new branch for this commit and start a pull request → назовите ветку lint-error → Propose changes → Create pull request. Дождитесь проверок. **До исправления** снимите блокировку и журнал lint (Details → ruff check .).

На вкладке Code переключитесь с main на lint-error. Удалите импорт и добавленные пустые строки. Нажмите Commit changes и сохраните прямо в lint-error, не создавая новую ветку. Вернитесь в тот же PR. Снимите три успешные проверки, затем Merge pull request → Confirm merge. Снимите статус Merged.

## 5. Второй pull request: неверный порог

Вернитесь в Code → main. В app/discount.py замените только `amount >= 5000` на `amount >= 6000`. Как в п. 4, создайте новую ветку threshold-error и PR в main. Не меняйте тесты. Снимите блокировку и откройте Details → tests → pytest. Ожидаются два сбоя: 5000 и 5001. Вернитесь в PR → Close pull request **без слияния**. Снимите статус Closed. Проверьте, что в main остался порог 5000.

## Перед сдачей

В Word замените выделенные подсказки снимками, оставьте подписи. Вставляйте снимки «В тексте», обрезайте лишнее, ширина до 15 см. Если подпись переехала на другую страницу, уменьшите высоту рисунка. Приложите к отчёту ZIP проекта. Не публикуйте отчёт с личными данными в открытом репозитории.
