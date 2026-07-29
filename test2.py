import json
import requests

from app.config import settings


MEALIE_URL = "http://192.168.1.189:9925"

headers = {
        "Authorization": f"Bearer {settings.mealie_api_key}",
        "Content-Type": "application/json",
    }
url = f"{settings.mealie_url}/api/recipes"

recipe = {
    "recipeIngredient":["1 cup flour", "2 eggs", "1/2 cup milk"],
}

def create_mealie_recipe(json_dict: dict) -> str:
    response = requests.post(
            url,
            headers=headers,
            json=json_dict
        )
    return response.json()

def patch_recipe(slug: str, json_dict: dict) -> str:
    url = f"{settings.mealie_url}/api/recipes/{slug}"
    response = requests.patch(
            url,
            headers=headers,
            json=json_dict
        )
    return response.json()

slug = create_mealie_recipe({"name": "name"})
print(patch_recipe(slug, recipe))