import aiosmtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from twilio.rest import Client as TwilioClient
from telegram import Bot
from telegram.error import TelegramError
from abc import ABC, abstractmethod
from typing import Optional
from config import NotificationChannel, logger
from settings import settings
import asyncio


class NotificationProvider(ABC):
    @abstractmethod
    async def send(self, recipient: str, subject: str, message: str) -> tuple[bool, Optional[str]]:
        pass
    @abstractmethod
    def get_channel(self) -> NotificationChannel:
        pass


class EmailProvider(NotificationProvider):
    def __init__(self):
        self.smtp_host = settings.SMTP_HOST
        self.smtp_port = settings.SMTP_PORT
        self.username = settings.SMTP_USERNAME
        self.password = settings.SMTP_PASSWORD
        self.from_email = settings.SMTP_FROM_EMAIL
    
    async def send(self, recipient: str, subject: str, message: str) -> tuple[bool, Optional[str]]:
        try:
            msg = MIMEMultipart('alternative')
            msg['Subject'] = subject
            msg['From'] = self.from_email
            msg['To'] = recipient
            
            text_part = MIMEText(message, 'plain', 'utf-8')
            html_part = MIMEText(f"""
                <html>
                    <body>
                        <h2>{subject}</h2>
                        <p>{message}</p>
                        <hr>
                        <p>
                             {settings.APP_NAME}
                        </p>
                    </body>
                </html>
            """, 'html', 'utf-8')
            
            msg.attach(text_part)
            msg.attach(html_part)
            
            async with aiosmtplib.SMTP(
                hostname=self.smtp_host,
                port=self.smtp_port,
                use_tls=False
            ) as smtp:
                await smtp.connect()
                await smtp.starttls()
                await smtp.login(self.username, self.password)
                await smtp.send_message(msg)
            
            logger.info(f"Email sendet {recipient}")
            return True, None
            
        except Exception as e:
            error_msg = f"email send error: {str(e)}"
            logger.error(error_msg)
            return False, error_msg
    
    def get_channel(self) -> NotificationChannel:
        return NotificationChannel.EMAIL


class SMSProvider(NotificationProvider):
    def __init__(self):
        self.client = TwilioClient(
            settings.TWILIO_ACCOUNT_SID,
            settings.TWILIO_AUTH_TOKEN
        )
        self.from_number = settings.TWILIO_PHONE_NUMBER
    
    async def send(self, recipient: str, subject: str, message: str) -> tuple[bool, Optional[str]]:
        try:
            loop = asyncio.get_event_loop()
            
            sms_body = f"{subject}\n\n{message}"
            
            if len(sms_body) > 1600:
                sms_body = sms_body[:1597] + "..."
            
            message_obj = await loop.run_in_executor(
                None,
                lambda: self.client.messages.create(
                    body=sms_body,
                    from_=self.from_number,
                    to=recipient
                )
            )
            
            logger.info(f"sms sended {recipient}, SID: {message_obj.sid}")
            return True, None
            
        except Exception as e:
            error_msg = f"sms error: {str(e)}"
            logger.error(error_msg)
            return False, error_msg
    
    def get_channel(self) -> NotificationChannel:
        return NotificationChannel.SMS


class TelegramProvider(NotificationProvider):
    def __init__(self):
        self.bot = Bot(token=settings.TELEGRAM_BOT_TOKEN)
    
    async def send(self, recipient: str, subject: str, message: str) -> tuple[bool, Optional[str]]:
        try:
            formatted_message = f"<b>{subject}</b>\n\n{message}"
            
            await self.bot.send_message(
                chat_id=recipient,
                text=formatted_message,
                parse_mode='HTML'
            )
            
            logger.info(f"telegram sms sended {recipient}")
            return True, None
            
        except TelegramError as e:
            error_msg = f"telegram sms error: {str(e)}"
            logger.error(error_msg)
            return False, error_msg
        except Exception as e:
            error_msg = f"error: {str(e)}"
            logger.error(error_msg)
            return False, error_msg
    
    def get_channel(self) -> NotificationChannel:
        return NotificationChannel.TELEGRAM
