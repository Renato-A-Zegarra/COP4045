import numpy as np
from image_blur import image_load, image_save, img_blur


# Part a
def img_miniature(img: np.ndarray) -> np.ndarray:
    """Apply a miniature effect to an image."""

    # Create a copy of the original image
    result = img.copy()

    # Get the height of the image
    height = img.shape[0]

    # Divide the image into five horizontal slices
    size = height // 5

    # Different levels of blurring for each slice
    levels = [25, 11, 1, 11, 25]

    for i in range(5):

        # Determine the starting and ending rows
        start = i * size
        end = (i + 1) * size

        # Include any remaining rows in the last slice
        if i == 4:
            end = height

        # Get the blurring level
        level = levels[i]

        # Keep the middle section in focus
        if level == 1:
            continue

        # Create the weight matrix for blurring
        weights = np.ones((level, level))

        # Apply the professor's blurring function
        blurred = img_blur(img, weights)

        # Copy the blurred section into the result
        result[start:end, :, :] = blurred[start:end, :, :]

    return result


# Part b
def main() -> None:
    """Load an image and save its miniature version."""

    # Load the original photograph
    filename = "Grand_Teton-800-480.jpg"
    img = image_load(filename)

    # Apply the miniature effect
    miniature = img_miniature(img)

    # Save the modified photograph
    image_save("Grand_Teton_miniature.png", miniature)

    print("Miniature image saved successfully.")


if __name__ == "__main__":
    main()