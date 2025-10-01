from fastapi import FastAPI, HTTPException, BackgroundTasks
from service import NotificationService
from models import NotificationResponse, NotificationRequest 
from config import logger
from setting import settings

app = FastAPI()

notification_service = NotificationService()


@app.post("/notify", response_model=NotificationResponse)
async def send_notification(
    request: NotificationRequest,
    background_tasks: BackgroundTasks
):

    try:
        response = await notification_service.send_notification(
            user_id=request.user_id,
            subject=request.subject,
            message=request.message,
            contacts=request.contacts,
            channels=request.channels
        )
        return response
    except Exception as e:
        logger.error(f"Ошибка обработки запроса: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )