from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
)

from app.handlers import (
    start,
    photo,
    text,
    finish,
)

from app.config import settings


def build_bot() -> Application:

    app = Application.builder()\
        .token(settings.telegram_token)\
        .build()

    app.add_handler(
        CommandHandler("start", start)
    )

    app.add_handler(
    CommandHandler(
        "finish",
        finish,
        )
    )


    app.add_handler(
        MessageHandler(
            filters.PHOTO,
            photo,
        )
    )

    app.add_handler(
        MessageHandler(
            filters.TEXT,
            text,
        )
    )

    return app