# 🔔 Notification Service API

Современный микросервис для отправки уведомлений через Email, SMS и Telegram с автоматическим fallback механизмом.

## ✨ Особенности

- 🚀 **Асинхронная архитектура** - высокая производительность благодаря FastAPI и async/await
- 🔄 **Автоматический Fallback** - если один канал недоступен, система автоматически пробует следующий
- 📧 **Email** - отправка через SMTP с поддержкой HTML
- 📱 **SMS** - интеграция с Twilio API
- ✈️ **Telegram** - отправка через Telegram Bot API
- 📊 **Массовая рассылка** - параллельная отправка множеству пользователей
- 🔍 **Детальное логирование** - отслеживание всех попыток доставки
- 📝 **Swagger документация** - автоматическая интерактивная документация API

## 📋 Требования

- Python 3.8+
- SMTP сервер (Gmail, Yandex, etc.)
- Twilio аккаунт (для SMS)
- Telegram Bot Token (для Telegram)

## 🚀 Быстрый старт

### 1. Клонирование и установка

```bash
# Клонируйте репозиторий
git clone <repository-url>
cd notification-service

# Создайте виртуальное окружение
python -m venv venv
source venv/bin/activate  # для Linux/Mac
# или
venv\Scripts\activate  # для Windows

# Установите зависимости
pip install -r requirements.txt
```

### 2. Создайте файл requirements.txt

```txt
fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
pydantic-settings==2.1.0
python-telegram-bot==20.7
aiosmtplib==3.0.1
twilio==8.10.0
python-dotenv==1.0.0
```

### 3. Настройка переменных окружения

Создайте файл `.env` в корне проекта:

```env
# SMTP настройки (пример для Gmail)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your_email@gmail.com
SMTP_PASSWORD=your_app_password
SMTP_FROM_EMAIL=your_email@gmail.com

# Twilio настройки
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+1234567890

# Telegram настройки
TELEGRAM_BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz

# Настройки приложения
APP_NAME=Notification Service
DEBUG=True
```

### 4. Настройка провайдеров

#### Gmail (SMTP)
1. Включите двухфакторную аутентификацию в Google аккаунте
2. Создайте пароль приложения: https://myaccount.google.com/apppasswords
3. Используйте этот пароль в `SMTP_PASSWORD`

#### Twilio (SMS)
1. Зарегистрируйтесь на https://www.twilio.com
2. Получите Account SID и Auth Token из консоли
3. Купите или получите тестовый номер телефона

#### Telegram Bot
1. Создайте бота через @BotFather в Telegram
2. Отправьте `/newbot` и следуйте инструкциям
3. Скопируйте полученный токен

### 5. Запуск сервиса

```bash
# Запуск в режиме разработки
python main.py

# Или через uvicorn
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Сервис будет доступен по адресу: http://localhost:8000

## 📚 API Документация

После запуска сервиса документация доступна по адресам:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔌 API Endpoints

### 1. Отправка одиночного уведомления

**POST** `/notify`

```bash
curl -X POST "http://localhost:8000/notify" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "subject": "Важное уведомление",
    "message": "Ваш заказ #12345 готов к получению!",
    "contacts": {
      "email": "user@example.com",
      "phone": "+79001234567",
      "telegram_id": "123456789",
      "preferred_channels": ["email", "sms", "telegram"]
    }
  }'
```

**Ответ:**
```json
{
  "user_id": 1,
  "success": true,
  "results": [
    {
      "channel": "email",
      "status": "success",
      "message": "Успешно отправлено",
      "timestamp": "2025-10-02T10:30:00"
    }
  ],
  "delivered_via": "email"
}
```
