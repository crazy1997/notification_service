from typing import Optional, List
from pydantic import BaseModel, EmailStrm, Field
from .config import NotificationChannel, NotificationStatus
from datetime import datetime


class NotificationResult(BaseModel):
    channel: NotificationChannel
    status: NotificationStatus
    message: str
    timestamp: datetime = Field(default_factory=datetime.now)
    error_details: Optional[str] = None


class UserContact(BaseModel):
    email: Optional[EmailStrm] = None
    phone: Optional[str] = None
    telegram_id: Optional[str] = None
    preferred_channels: List[NotificationChannel] = [
        NotificationChannel.EMAIL,
        NotificationChannel.SMS,
        NotificationChannel.TELEGRAM
    ]


class NotificationRequest(BaseModel):
    user_id: int
    subject: str
    message: str
    contacts: UserContact
    channels: Optional[List[NotificationChannel]] = None


class BulkNotificationRequest(BaseModel):
    users: List[NotificationRequest]
    subject: str
    message: str


class NotificationResponse(BaseModel):
    user_id: int
    success: bool
    results: List[NotificationResult]
    delivered_via: Optional[NotificationChannel] = None