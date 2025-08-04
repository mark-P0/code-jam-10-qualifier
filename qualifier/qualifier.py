from PIL import Image


def are_all_unique(seq: list) -> bool:
    return len(set(seq)) == len(seq)


def valid_input(
    image_size: tuple[int, int], tile_size: tuple[int, int], ordering: list[int]
) -> bool:
    """
    Return True if the given input allows the rearrangement of the image,
    False otherwise.

    The tile size must divide each image dimension without remainders,
    and `ordering` must use each input tile exactly
    once.
    """

    xi, yi = image_size
    xt, yt = tile_size

    if xi % xt != 0:
        return False
    if yi % yt != 0:
        return False

    tiles_per_row = xi // xt
    tiles_per_col = yi // yt
    tile_ct = tiles_per_row * tiles_per_col
    if len(ordering) != tile_ct:
        return False

    if not are_all_unique(ordering):
        return False

    return True


def rearrange_tiles(
    image_path: str, tile_size: tuple[int, int], ordering: list[int], out_path: str
) -> None:
    """
    Rearrange the image.

    The image is given in `image_path`. Split it into tiles of size `tile_size`,
    and rearrange them by `ordering`.
    The new image needs to be saved under `out_path`.

    The tile size must divide each image dimension without remainders,
    and `ordering` must use each input tile exactly
    once. If these conditions do not hold, raise a ValueError with the message:
    "The tile size or ordering are not valid for the given image".
    """

    img = Image.open(image_path)

    is_valid = valid_input(img.size, tile_size, ordering)
    if not is_valid:
        raise ValueError("The tile size or ordering are not valid for the given image")

    xi, yi = img.size
    xt, yt = tile_size

    coordinates = [
        (left, upper, right, lower)
        for upper in range(0, yi, yt)
        for left in range(0, xi, xt)
        if (right := left + xt)
        if (lower := upper + yt)
    ]
    tiles = [img.crop(coordinate) for coordinate in coordinates]

    canvas = Image.new(img.mode, img.size)  # Could also simply be `img.copy()`

    idx = 0  # Manual counting to "simplify" things...
    for y_idx in range(yi // yt):
        for x_idx in range(xi // xt):
            location = (x_idx * xt, y_idx * yt)
            tile = tiles[ordering[idx]]
            canvas.paste(tile, location)
            idx += 1

    canvas.save(out_path)


# if __name__ == "__main__":
#     ordering: list[int]
#     with open("images/pydis_logo_order.txt") as f:
#         ordering = [int(x) for x in f.read().strip().splitlines()]
#
#     rearrange_tiles(
#         "images/pydis_logo_scrambled.png",
#         (256, 256),
#         ordering,
#         "images/out_path.png",
#     )
