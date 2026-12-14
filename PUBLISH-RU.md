# Публикация и первая сборка
1. Создайте пустой репозиторий altai-keyboard на github.com/new (Public, если готовы раскрыть исходники).
2. Распакуйте архив, откройте терминал в его корне.
3. Выполните команды ниже, заменив USER своим логином.
```sh
git init
git add .
git commit -m "Altai keyboard 0.8 draft"
git branch -M main
git remote add origin https://github.com/USER/altai-keyboard.git
git push -u origin main
```
4. Откройте Actions → Build Altai keyboard → Run workflow. Скачайте артефакт или журнал ошибки.
5. В Keyman Developer создайте пакет согласно BUILD.md. Проверьте его на Android/iOS по TEST-PLAN.md.
6. Перед открытием репозитория подтвердите права на код и лицензию; не объявляйте поддержку Unicode до официального принятия.
7. Отдельно запросите у CLDR процедуру добавления локали alt.
