import json
import requests

from app.config import settings


MEALIE_URL = "http://192.168.1.189:9925"


# Paste Gemini output between the triple quotes
GEMINI_OUTPUT = r'''
{
  "name": "Smokey Aubergine Parmigiana",
  "recipeYield": "2 servings",
  "recipeIngredient": [
    "300g Mozzarella Balls",
    "2x Aubergines / Eggplants, Medium",
    "6 tbsp Olive Oil",
    "5 cloves Garlic",
    "1 tbsp Smoked Paprika",
    "400g Tinned Chopped Tomatoes",
    "50g Dried Panko Breadcrumbs",
    "30g Hard Italian Cheese",
    "60g Rocket / Arugula",
    "1x Lemon",
    "15g Fresh Basil"
  ],
  "recipeInstructions": [
    {
      "text": "Preheat and prep: Preheat the oven to 230°C. Tear 2 mozzarella balls - about 300g into a sieve over a bowl. This will help release the moisture so that the final dish isn't too wet. Discard the liquid."
    },
    {
      "text": "Get the aubergine ready: Add 2 medium aubergines to a baking dish that is large enough for both of them. Drizzle them with 1 tbsp of olive oil and rub it over. Poke holes all over the aubergines with a knife."
    },
    {
      "text": "Roast: Pop into the oven to roast for 25 minutes, turning halfway, until the aubergines are softened, slightly charred, and cooked through. Meanwhile, get on with the rest of the dish."
    },
    {
      "text": "Fry the garlic: Peel and mince 4 cloves of garlic. Add them to a medium saucepan along with 2 tbsp of olive oil. Place the pan over medium heat and slowly fry for 2-3 minutes, until the garlic starts to colour."
    },
    {
      "text": "Add the paprika and tomato: Add 1 tbsp of smoked paprika and fry for a further 20-30 seconds, until very fragrant, add 1x 400g tin of chopped tomatoes to the pan along with a generous pinch of salt. Simmer for 6-8 minutes, until reduced by 1/3. Get on with the rest of the dish in the next steps while you wait."
    },
    {
      "text": "Preheat the pan: Tip the remaining 3 tbsp of oil into a small frying pan and place it over medium heat."
    },
    {
      "text": "Fry the panko: Once the oil starts to shimmer and loosen, tip in 50g of panko breadcrumbs and fry for 4-5 minutes, tossing regularly, until golden and crisp."
    },
    {
      "text": "Add some garlic: Once the crumbs are golden, take the pan off the heat. Peel, then finely grate in 1 clove of garlic. Give everything another toss - the garlic will cook in the residual heat."
    },
    {
      "text": "Grate the cheese: Let the crumbs cool completely, before finely grating in 30g of cheese. Give it a final toss and set aside while you get on with the rest of the dish."
    },
    {
      "text": "Get layering: Remove the aubergines from the oven and cut a slit down the middle being sure not to go all the way through. Add a layer of sauce to each aubergine followed by some of the torn cheese. Continue alternating finishing with a layer of cheese on top."
    },
    {
      "text": "Get it in the oven: Bake in the oven for another 6-8 minutes to melt the cheese and heat everything through. Get on with the side salad while this bakes."
    },
    {
      "text": "Make the salad: In a large bowl, finely grate in the zest from 1 lemon, then squeeze in the juice. Once the aubergines are done, add 60g of rocket and 15g of basil leaves to the bowl and toss gently to coat. Season with a pinch of salt and fresh cracked pepper."
    },
    {
      "text": "Finish to serve: Serve each aubergine on a plate and generously sprinkle over the cheesy panko breadcrumbs. Add a heaped pile of the salad on the side and tuck in!"
    }
  ],
  "tags": [
    "pack: All About The Veg",
    "veggie",
    "low carb",
    "nut free",
    "egg free"
  ]
}
'''


def create_recipe(recipe: dict) -> dict:
    payload = {
        "includeTags": True,
        "includeCategories": True,
        "data": recipe,
        "url": ""
    }
    headers = {
            "Authorization": f"Bearer {settings.mealie_api_key}",
            "Content-Type": "application/json",
        }
    url = f"{settings.mealie_url}/api/recipes/"
    slug = requests.post(
        url,
        headers=headers,
        json={"name": "name"}
    )
    print(slug)
    
    url = f"{settings.mealie_url}/api/recipes/{slug}"
    response = requests.patch(
        url,
        headers=headers,
        json=recipe
    )

    if response.status_code >= 400:
        print("Status:", response.status_code)
        print("Response:")
        print(response.text)
    response.raise_for_status()

    return response.json()


def create_json(json_str: str) -> dict:
    """
    Create a recipe in Mealie from a JSON string.
    """
    try:
        recipe_json = json.loads(json_str)
        return recipe_json
    except json.JSONDecodeError as e:
        print("Gemini JSON is invalid:")
        print(e)
    return None

def clean_json(json_str: str) -> str:
    cleaned = json_str
    return cleaned

if __name__ == "__main__":
    import asyncio

    asyncio.run(create_recipe(create_json(clean_json(GEMINI_OUTPUT))))