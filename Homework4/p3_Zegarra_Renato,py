import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from typing import Iterator


def image_load(filename: str) -> np.ndarray:
    """Load an image file into an ndarray."""
    return plt.imread(filename)


# Part a
def convert_bw(img: np.ndarray) -> np.ndarray:
    """Convert a color image to black and white."""

    # Calculate the average of the RGB values
    avg = np.mean(img, axis=2).astype(np.uint8)

    # Create an array with three color channels
    bw = np.zeros(img.shape, dtype=np.uint8)

    # Use broadcasting to assign the average to each channel
    bw[:, :, :] = avg[:, :, np.newaxis]

    return bw


# Part b
def image_gen(filename: str, steps: int = 30) -> Iterator[np.ndarray]:
    """Generate images transitioning between color and grayscale."""

    # Load the original color image
    img1 = image_load(filename)

    # Convert the original image to black and white
    img2 = convert_bw(img1)

    # Go from color to black and white and back to color
    svalues = np.hstack([
        np.linspace(0.0, 1.0, steps),
        np.linspace(1.0, 0.0, steps)
    ])

    # Create the intermediate images
    images = [
        np.uint8(img1 * (1.0 - s) + img2 * s)
        for s in svalues
    ]

    # Repeat the animation continuously
    while True:
        for img in images:
            yield img


# Part c
def main() -> None:
    """Display the color to black and white animation."""

    filename = "florida-keys-800-480.jpg"

    fig = plt.figure()

    # Display the original image
    im = plt.imshow(
        image_load(filename),
        interpolation="none",
        animated=True
    )

    # Create the image generator
    imggen = image_gen(filename, steps=30)

    def updatefig(*args):
        """Update the image for each animation frame."""

        img_array = next(imggen)
        im.set_array(img_array)

        return (im,)

    # Update the animation every 60 milliseconds
    ani = animation.FuncAnimation(
        fig, updatefig, interval=60, blit=False,
        cache_frame_data=False
    )

    plt.title("Fade to Black and White")
    plt.show()


if __name__ == "__main__":
    main()