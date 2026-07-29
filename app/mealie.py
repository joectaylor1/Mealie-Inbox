"""
Functions for communicating with the Mealie API.

This module is responsible for creating recipes in Mealie.
"""

import requests

from app.config import settings

HEADERS = {
            "Authorization": f"Bearer {settings.mealie_api_key}",
            "Content-Type": "application/json",
        }

def create_recipe(json_name) -> dict:
    url = f"{settings.mealie_url}/api/recipes"
    response = requests.post(
            url,
            headers=HEADERS,
            json=json_name
        )
    print(f"Response from create_recipe: {response.status_code} - {response.text}")
    response.raise_for_status()
    return response.json()

def patch_recipe(slug: str, json_dict: dict) -> str:
    url = f"{settings.mealie_url}/api/recipes/{slug}"
    print(f"Patching: {url}")
    print(f"Payload: {json_dict}")
    response = requests.patch(
            url,
            headers=HEADERS,
            json=json_dict
        )
    print(f"Response from patch_recipe: {response.status_code} - {response.json()}")
    response.raise_for_status()
    return response.json()

def upload_recipe_image(slug: str, image_path: str) -> dict:
    url = f"{settings.mealie_url}/api/recipes/{slug}/image"
    headers = {
        "Authorization": f"Bearer {settings.mealie_api_key}",
    }
    with open(image_path, "rb") as image_file:
        response = requests.put(
            url,
            headers=headers,
            files={
                "image": image_file
            },
            data = {
                "extension": "jpg"
            }
        )

    response.raise_for_status()

    return response.json()