from telegram import Update
from telegram.ext import ContextTypes
from app.file_storage import save_photo
from app.inbox import add_image, finish_job
from app.processor import process_recipe

async def photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Receives a Telegram photo,downloads it, and saves it locally.
    """

    # Telegram sends multiple sizes of the same image. The last item is the largest version.
    if not update.message.photo:
        await update.message.reply_text(
            "I couldn't find an image."
        )
        return
    telegram_photo = update.message.photo[-1]

    # Get the actual file from Telegram servers.
    file = await context.bot.get_file(
        telegram_photo.file_id
    )

    # Download the image into memory.
    image_bytes = await file.download_as_bytearray()

    # Save it locally.
    filename = save_photo(
        bytes(image_bytes)
    )

    job = await add_image(
        update.message.from_user.id,
        filename,
        process_recipe,
        context.bot,
    )
    await update.message.reply_text(
        f"""
📷 Screenshot received

Recipe currently has:
{len(job.images)} image(s)

I'll process it when you stop sending images.
"""
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Bot Started! Please send me recipe screenshots."
    )


async def text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Please send me recipe screenshots."
    )

async def finish(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    """
    Manually finish a recipe.
    """

    success = await finish_job(
        update.message.from_user.id,
        process_recipe,
    )

    if not success:
        await update.message.reply_text(
            "I don't have any screenshots waiting."
        )