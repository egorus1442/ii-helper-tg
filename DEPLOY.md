# Инструкция по Деплою через Docker

Быстрый запуск Telegram бота с помощью Docker.

## 🚀 Быстрый старт (одна команда)

### Шаг 1: Настройте .env файл

Создайте `.env` файл в корне проекта:

```bash
cp .env.example .env
nano .env  # или любой другой редактор
```

Добавьте ваши токены:
```env
TELEGRAM_BOT_TOKEN=ваш_токен_от_BotFather
OPENROUTER_KEY=ваш_ключ_от_OpenRouter
```

### Шаг 2: Запустите бота

```bash
docker-compose up -d
```

**Готово!** 🎉 Бот запущен и работает в фоне.

---

## 📋 Полезные команды

### Запуск

```bash
# Запустить в фоне
docker-compose up -d

# Запустить с отображением логов
docker-compose up

# Пересобрать и запустить (после изменений кода)
docker-compose up -d --build
```

### Логи

```bash
# Просмотр логов
docker-compose logs

# Просмотр логов в реальном времени
docker-compose logs -f

# Последние 100 строк логов
docker-compose logs --tail 100
```

### Остановка

```bash
# Остановить бота
docker-compose down

# Остановить и удалить все (включая volumes)
docker-compose down -v
```

### Перезапуск

```bash
# Перезапустить бота
docker-compose restart

# Перезапустить после изменения кода
docker-compose down && docker-compose up -d --build
```

### Статус

```bash
# Проверить статус контейнера
docker-compose ps

# Подробная информация
docker ps
```

---

## 🔧 Альтернативный запуск (чистый Docker без compose)

### Сборка образа

```bash
docker build -t telegram-ai-bot .
```

### Запуск контейнера

```bash
docker run -d \
  --name ai-telegram-bot \
  --restart unless-stopped \
  --env-file .env \
  telegram-ai-bot
```

### Просмотр логов

```bash
docker logs -f ai-telegram-bot
```

### Остановка

```bash
docker stop ai-telegram-bot
docker rm ai-telegram-bot
```

---

## 🌐 Деплой на сервер

### Вариант 1: Через Git

```bash
# На сервере
git clone <your-repo-url>
cd bot-helper

# Создайте .env файл
nano .env
# Добавьте токены

# Запустите
docker-compose up -d
```

### Вариант 2: Копирование файлов

```bash
# С локальной машины
scp -r bot-helper/ user@server:/path/to/

# На сервере
cd /path/to/bot-helper
nano .env  # Добавьте токены
docker-compose up -d
```

---

## 🔒 Безопасность

### Убедитесь что .env не в Git

```bash
# Проверьте .gitignore
cat .gitignore | grep .env
```

Должна быть строка: `.env`

### Права доступа к .env

```bash
chmod 600 .env
```

---

## 🐛 Решение проблем

### Бот не запускается

```bash
# Проверьте логи
docker-compose logs

# Проверьте что .env файл существует
ls -la .env

# Проверьте содержимое (без показа токенов)
cat .env | sed 's/=.*/=***/'
```

### Бот не отвечает

```bash
# Проверьте что контейнер запущен
docker-compose ps

# Перезапустите
docker-compose restart
```

### Ошибки API

```bash
# Проверьте логи на ошибки OpenRouter
docker-compose logs | grep -i error

# Проверьте что токены правильные
docker-compose exec telegram-bot env | grep TOKEN
```

### Обновление кода

```bash
# Остановите бота
docker-compose down

# Обновите код (git pull или скопируйте файлы)
git pull

# Пересоберите и запустите
docker-compose up -d --build
```

---

## 📊 Мониторинг

### Использование ресурсов

```bash
# Статистика контейнера
docker stats ai-telegram-bot

# Размер образа
docker images | grep telegram-ai-bot
```

### Автоматический перезапуск

Docker Compose настроен на автоматический перезапуск (`restart: unless-stopped`), 
поэтому бот перезапустится:
- После перезагрузки сервера
- После сбоя приложения
- После обновления Docker

---

## 🔄 Обновление до новой версии

```bash
# Остановите текущую версию
docker-compose down

# Обновите код
git pull  # или скопируйте новые файлы

# Пересоберите образ
docker-compose build --no-cache

# Запустите новую версию
docker-compose up -d

# Проверьте логи
docker-compose logs -f
```

---

## 💡 Полезные советы

1. **Логи в файл:** Логи автоматически ротируются (макс. 10MB × 3 файла)
2. **Часовой пояс:** Установлен `Europe/Moscow`, можно изменить в `docker-compose.yml`
3. **Автозапуск:** Бот запустится автоматически при старте системы
4. **Обновления:** Просто `git pull && docker-compose up -d --build`

---

## 📝 Структура проекта

```
bot-helper/
├── Dockerfile              # Инструкции для сборки образа
├── docker-compose.yml      # Оркестрация контейнера
├── .dockerignore          # Исключения при сборке
├── .env                   # Переменные окружения (не в git!)
├── .env.example           # Пример .env
├── requirements.txt       # Python зависимости
├── bot.py                 # Основной код бота
├── config.py              # Конфигурация
├── openrouter_client.py   # OpenRouter клиент
├── query_classifier.py    # Классификатор запросов
└── DEPLOY.md             # Эта инструкция
```

---

## ✅ Чек-лист перед деплоем

- [ ] Создан `.env` файл с токенами
- [ ] `.env` добавлен в `.gitignore`
- [ ] Установлен Docker и Docker Compose
- [ ] Токены проверены и валидны
- [ ] OpenRouter аккаунт имеет баланс
- [ ] Бот добавлен в нужные группы
- [ ] Group Privacy выключен в @BotFather

---

**Готово к деплою! 🚀**

Запустите `docker-compose up -d` и наслаждайтесь работой бота!

