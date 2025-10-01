from typing import Dict, Optional, List
from config import NotificationChannel, logger, NotificationStatus
from providers import NotificationProvider, EmailProvider, SMSProvider, TelegramProvider 
from models import UserContact, NotificationResponse, NotificationResult

class NotificationService:
    def __init__(self):
        self.providers: Dict[NotificationChannel, NotificationProvider] = {
            NotificationChannel.EMAIL: EmailProvider(),
            NotificationChannel.SMS: SMSProvider(),
            NotificationChannel.TELEGRAM: TelegramProvider()
        }
    
    def _get_recipient_for_channel(
        self,
        contacts: UserContact,
        channel: NotificationChannel
    ) -> Optional[str]:
        if channel == NotificationChannel.EMAIL:
            return contacts.email
        elif channel == NotificationChannel.SMS:
            return contacts.phone
        elif channel == NotificationChannel.TELEGRAM:
            return contacts.telegram_id
        return None
    
    async def send_notification(
        self,
        user_id: int,
        subject: str,
        message: str,
        contacts: UserContact,
        channels: Optional[List[NotificationChannel]] = None
    ) -> NotificationResponse:
        if channels is None:
            channels = contacts.preferred_channels
        
        results = []
        delivered_via = None
        
        logger.info(f"📤 Отправка уведомления пользователю ID: {user_id}")
        
        for channel in channels:
            recipient = self._get_recipient_for_channel(contacts, channel)
            
            if not recipient:
                result = NotificationResult(
                    channel=channel,
                    status=NotificationStatus.FAILED,
                    message=f"Контакт для {channel.value} не указан",
                    error_details="Missing contact information"
                )
                results.append(result)
                logger.warning(f"{channel.value.upper()}: контакт не указан")
                continue
            
            provider = self.providers[channel]
            
            try:
                success, error_msg = await provider.send(recipient, subject, message)
                
                if success:
                    result = NotificationResult(
                        channel=channel,
                        status=NotificationStatus.SUCCESS,
                        message="Успешно отправлено"
                    )
                    results.append(result)
                    delivered_via = channel
                    logger.info(f"{channel.value.upper()}: доставлено")
                    break 
                else:
                    result = NotificationResult(
                        channel=channel,
                        status=NotificationStatus.FAILED,
                        message="Не удалось отправить",
                        error_details=error_msg
                    )
                    results.append(result)
                    logger.warning(f"{channel.value.upper()}: пробуем следующий")
                    
            except Exception as e:
                result = NotificationResult(
                    channel=channel,
                    status=NotificationStatus.FAILED,
                    message="Критическая ошибка",
                    error_details=str(e)
                )
                results.append(result)
                logger.error(f"{channel.value.upper()}: исключение - {e}")
        
        success = delivered_via is not None
        
        if not success:
            logger.error(f"Не удалось доставить уведомление пользователю {user_id}")
        
        return NotificationResponse(
            user_id=user_id,
            success=success,
            results=results,
            delivered_via=delivered_via
        )