"""
Temporary recipe inbox.
"""

from dataclasses import dataclass, field
from datetime import datetime
import asyncio


@dataclass
class RecipeJob:
    """
    Represents one recipe currently being uploaded.
    """

    user_id: int

    # List of temporary image filenames
    images: list[str] = field(default_factory=list)

    # Timer task that will process after inactivity
    timer: asyncio.Task | None = None

    bot: object = None

    created: datetime = field(
        default_factory=datetime.now
    )


# Current active jobs.
# Key = Telegram user ID
active_jobs: dict[int, RecipeJob] = {}


# How long to wait after the last image
# before automatically finishing.
INACTIVITY_SECONDS = 10


async def add_image(
    user_id: int,
    filename: str,
    process_callback,
    bot,
):
    """
    Add an image to a user's current recipe.

    Every new image resets the timer.
    """

    # Create a new job if needed
    if user_id not in active_jobs:
        active_jobs[user_id] = RecipeJob(
            user_id=user_id,
            bot=bot,
        )

    job = active_jobs[user_id]

    # Add the new image
    job.images.append(filename)


    # Cancel the previous timer
    if job.timer:
        job.timer.cancel()


    # Start a new timer
    job.timer = asyncio.create_task(
        finish_after_timeout(
            user_id,
            process_callback,
        )
    )


    return job


async def finish_after_timeout(
    user_id: int,
    process_callback,
):
    """
    Waits for inactivity.

    If no more images arrive,
    process the recipe.
    """

    try:
        await asyncio.sleep(
            INACTIVITY_SECONDS
        )

        await process_job(
            user_id,
            process_callback,
        )

    except asyncio.CancelledError:
        # Another image arrived.
        # The timer was intentionally reset.
        pass



async def finish_job(
    user_id: int,
    process_callback,
):
    """
    Manual finish command.
    """

    job = active_jobs.get(user_id)

    if not job:
        return False


    # Cancel timer if it exists
    if job.timer:
        job.timer.cancel()


    await process_job(
        user_id,
        process_callback,
    )

    return True



async def process_job(
    user_id: int,
    process_callback,
):
    """
    Hands the images to the processing stage.

    Currently this will just print.
    Later this becomes Gemini.
    """

    job = active_jobs.get(user_id)

    if not job:
        return


    try:
        await process_callback(
            job.images,
            job.bot,
            job.user_id,
        )

    finally:
        # Remove the job afterwards
        del active_jobs[user_id]