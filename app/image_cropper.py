from PIL import Image


def crop_recipe_image(image_source: dict, output_path: str = "./data/recipe_image.jpg") -> str:

    filename = f"./data/uploads/{image_source['filename']}"
    crop = image_source["crop"]

    img = Image.open(filename)

    width, height = img.size

    left = int(width * crop["left"] / 100)
    top = int(height * crop["top"] / 100)
    right = int(width * crop["right"] / 100)
    bottom = int(height * crop["bottom"] / 100)

    cropped = img.crop(
        (
            left,
            top,
            right,
            bottom
        )
    )

    cropped.save(output_path)

    return output_path