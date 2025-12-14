# Инструкция по загрузке в GitHub

Пошаговая инструкция для загрузки проекта в репозиторий https://github.com/egorus1442/ii-helper-tg

## 🚀 Быстрая загрузка (копируй команды по порядку)

```bash
# 1. Перейдите в директорию проекта
cd /Users/null444/Desktop/Work/bot-helper

# 2. Инициализируйте git (если еще не сделано)
git init

# 3. Добавьте все файлы
git add .

# 4. Сделайте первый коммит
git commit -m "Initial commit: AI Telegram bot with smart routing"

# 5. Добавьте удаленный репозиторий
git remote add origin https://github.com/egorus1442/ii-helper-tg.git

# 6. Отправьте код на GitHub
git branch -M main
git push -u origin main
```

**Готово!** Код загружен на GitHub! 🎉

---

## 📋 Подробная инструкция

### Шаг 1: Убедитесь что .env не попадет в Git

```bash
# Проверьте что .env в .gitignore
cat .gitignore | grep .env
```

Должна быть строка `.env` - это важно для безопасности! 🔒

### Шаг 2: Проверьте что будет загружено

```bash
git status
```

Убедитесь что `.env` **НЕ** в списке файлов для коммита!

### Шаг 3: Загрузка

```bash
# Инициализация
git init

# Добавление файлов
git add .

# Коммит
git commit -m "feat: AI Telegram bot with Perplexity, Claude, Gemini routing

- Smart query classification (search/complex/casual)
- Automatic model selection based on query type
- Conversation history (last 6 messages)
- Cost tracking in rubles
- Docker deployment support
- Russian language support"

# Подключение к GitHub
git remote add origin https://github.com/egorus1442/ii-helper-tg.git

# Отправка
git branch -M main
git push -u origin main
```

### Шаг 4: Проверка

Откройте https://github.com/egorus1442/ii-helper-tg - там должен появиться весь код!

---

## 🔐 Важно: Безопасность

### Что НЕ должно попасть в Git:

- ❌ `.env` - содержит токены
- ❌ `__pycache__/` - кэш Python
- ❌ `.venv/` - виртуальное окружение

Все это уже в `.gitignore`, но **дважды проверьте**:

```bash
# Проверьте что .env НЕ отслеживается
git status | grep .env
```

Если `.env` появился в списке - **НЕ КОММИТЬТЕ!** Удалите его:

```bash
git rm --cached .env
git commit -m "Remove .env from tracking"
```

---

## 📝 Обновление кода в будущем

После внесения изменений:

```bash
# 1. Проверьте изменения
git status

# 2. Добавьте файлы
git add .

# 3. Сделайте коммит
git commit -m "Описание изменений"

# 4. Отправьте на GitHub
git push
```

---

## 🌟 Создание красивого README на GitHub

После загрузки кода, GitHub покажет `README.md` или `README_RU.md` на главной странице.

Рекомендуем использовать `README_RU.md` как основной:

```bash
# Переименуйте (опционально)
mv README_RU.md README.md
git add README.md
git commit -m "docs: Use Russian README as main"
git push
```

---

## 🔧 Если возникнут проблемы

### Ошибка: "repository not found"

Убедитесь что:
1. URL правильный: `https://github.com/egorus1442/ii-helper-tg.git`
2. Вы авторизованы в Git:
   ```bash
   git config --global user.name "Ваше Имя"
   git config --global user.email "ваш@email.com"
   ```

### Ошибка: "authentication failed"

GitHub требует Personal Access Token вместо пароля:

1. Перейдите: https://github.com/settings/tokens
2. Generate new token (classic)
3. Выберите scope: `repo`
4. Используйте токен вместо пароля при `git push`

Или используйте SSH:
```bash
git remote set-url origin git@github.com:egorus1442/ii-helper-tg.git
```

### Ошибка: "Updates were rejected"

Репозиторий не пустой. Сначала получите изменения:

```bash
git pull origin main --allow-unrelated-histories
git push -u origin main
```

---

## 📦 Что будет загружено

```
ii-helper-tg/
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── bot.py
├── config.py
├── openrouter_client.py
├── query_classifier.py
├── README.md
├── README_RU.md
├── DEPLOY.md
└── GIT_DEPLOY.md
```

**НЕ будет** загружено (из .gitignore):
- `.env` - токены
- `__pycache__/` - кэш
- `.venv/` - окружение

---

**Готово к загрузке! Запустите команды выше! 🚀**

