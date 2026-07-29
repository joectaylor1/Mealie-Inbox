import os

from google import genai
from google.genai import types

from app.config import settings


# Create the Gemini client
client = genai.Client(
    api_key=settings.gemini_api_key
)


async def extract_recipe(images: list[str]):
    """
    Sends recipe screenshots to Gemini
    and returns the extracted recipe.
    """

    print("Before Gem")
    prompt = """
Extract this recipe from the screenshots. Please only include the recipe in JSON format that is compatible with Mealie.

Return:

Recipe name:

Ingredients:
- ingredient and quantity

Method:
1. numbered cooking steps

Include quantities where available.
Most recipes sent will be part of a pack of 3 recipes. Please add a tag to the recipes saying "pack: packname". 
The json will be sent to mealie so please make sure the json is valid and can be parsed by mealie.
Return ONLY valid JSON.
In the extras please use an additional name value pair of "pack": "packname" if the recipe is part of a pack of recipes. If it is not part of a pack, put it as none.
The image section should define the coordinates of where the screenshot can be cropped to produce a clean image of the end result of the recipe. and the name that it came from.

Do not wrap it in markdown.

Do not include ```json.

The response must be parseable by Python's json.loads(). The schema is as follows:
{
  "name": "string",
  "recipeServings": 0,
  "recipeYieldQuantity": 0,
  "recipeYield": "string",
  "totalTime": "string",
  "prepTime": "string",
  "cookTime": "string",
  "performTime": "string",
  "description": "",
  "tags": [],
  "recipeIngredient": [],
  "recipeInstructions": [
      {"text": "string"} # repeat the text string for eachs step in the recipe
      ],
  "nutrition": {
    "calories": "string",
    "carbohydrateContent": "string",
    "cholesterolContent": "string",
    "fatContent": "string",
    "fiberContent": "string",
    "proteinContent": "string",
    "saturatedFatContent": "string",
    "sodiumContent": "string",
    "sugarContent": "string",
    "transFatContent": "string",
    "unsaturatedFatContent": "string"
  },
  "extras": {},
    
  "image": {
    "filename": "string", #include.jpg at the end of the string
    "crop": {
      "top": int,
      "left": int,
      "bottom": int,
      "right": int
    }
  },
}
Please try to fill them all in based on the information available. But don't guess if you can't find it.
"""


    contents = [
        prompt
    ]


    # Load each image
    for image in images:
        path = settings.UPLOAD_FOLDER / image
        with open(path, "rb") as image_file:
            contents.append(
                f"Image filename: {os.path.basename(path)}"
            )

            contents.append(
                types.Part.from_bytes(
                    data=image_file.read(),
                    mime_type="image/jpeg",
                )
            )

    print("Images loaded")
    response = await client.aio.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=contents,
    )
    print("Gemini response received")


    return response.text