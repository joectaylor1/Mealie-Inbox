from app.gemini import extract_recipe
from app.mealie import create_recipe, patch_recipe#, upload_recipe_image
#from app.image_cropper import crop_recipe_image

import json
import os


async def send_message (bot, user_id: int, text: str):
    await bot.send_message(
        chat_id=user_id,
        text=text
    )
    print(text)
    return

def create_recipe_process(recipe: dict, name: str, image_data: dict) -> dict:
    slug = create_recipe({"name": name}).strip('"')
    patch_recipe(slug, recipe)
    # cropped_image_path = crop_recipe_image(image_data)
    # upload_recipe_image(slug, cropped_image_path)
    return 

async def process_recipe(
    images: list[str],
    bot,
    user_id: int,
    ):
    """
    Receives all screenshots belonging
    to one recipe.
    """
    try:
        await send_message(bot, user_id, "Processing recipe:")
        for image in images:
                print(f" - {image}" )

        await send_message(bot, user_id, "Sending to Gemini...")
        recipe = await extract_recipe(images)
        print(recipe)
        recipe_json = json.loads(recipe)
        await send_message(bot, user_id, "Sending to Mealie")

        name = recipe_json.get("name", "Unnamed Recipe")
        image_data = recipe_json.get("image", {})
        recipe_json.pop("image", None)
        create_recipe_process(recipe_json, name, image_data)

        await send_message(bot, user_id, "Recipe imported successfully!")


    except Exception as e:
         await send_message(bot, user_id, f"❌ Import failed\n\n{e}")

    finally:
        for image in images:
            if os.path.exists(image):
                os.remove(image)
