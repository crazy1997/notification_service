from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # SMTP Settings
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USERNAME: str = ""
    SMTP_PASSWORD: str = ""
    SMTP_FROM_EMAIL: str = ""
    
    # Twilio Settings
    TWILIO_ACCOUNT_SID: str = ""
    TWILIO_AUTH_TOKEN: str = ""
    TWILIO_PHONE_NUMBER: str = ""
    
    # Telegram Settings
    TELEGRAM_BOT_TOKEN: str = ""
    
    # App Settings
    APP_NAME: str = "Notification Service"
    DEBUG: bool = True
    
    class Config:
        env_file = ".env"


settings = Settings()