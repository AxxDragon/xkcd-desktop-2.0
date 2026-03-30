"""
In this module the function to create a xkcd-wallpaper PNG-file from given metadata in a given directory path is
provided.

The completed wallpaper includes:
    - a black background with proportions based on the screen size
    - the comic's number and title in big white text at the top
    - the comic in a white frame with rounded corners
    - the comic's alt-text in smaller white text at the bottom
    - credit to xkcd.com in small grey text at the very bottom right

Error messages will be displayed for non-static comics, or comics with too long alt-texts
"""
import requests
from io import BytesIO
import tkinter
from PIL import Image, ImageDraw, ImageFont


def find_closest_index(text, index, char=" "):
    """
    Finds the index of the closest instance of a character to an index in a string.

    :param text: <str> # the string that the index should be found in
    :param index: <int> # the index in the string that marks the closest index
    :param char: <str> # the character that is looked for, " " by default
    :return: <int> or None # returns the found index, or None if no instance was found
    """

    # find the closest instance to the left and right
    left_index = text.rfind(char, 0, index)
    right_index = text.find(char, index)

    # compare to give out the closer index, or none if no instance present
    if left_index == -1 and right_index == -1:
        return None
    elif left_index == -1:
        return right_index
    elif right_index == -1:
        return left_index
    else:
        return left_index if abs(index - left_index) <= abs(right_index - index) else right_index


def alt_break(text, font, max_width, max_lines=4):
    """
    Takes a string and returns the string with linebreaks to fit a specified width, or a string with an error message
    when the string cant be broken up to fit the criteria.

    :param text: <str>                  # string with the text to be processed
    :param font: <PIL.ImageFont>        # pillow font object for the text
    :param max_width: <int>             # maximum width the text can have
    :param max_lines: <int>             # maximum of lines the text can be broken up into, optional, 4 by default
    :return: <str>                      # string with the processed text, or an error message
    """

    # declare variables to keep count of the loops and process the text
    count = 1
    test_text = text

    # loop as long as the text doesn't fit within the maximum width
    while any(font.getlength(line) > max_width for line in test_text.split("\n")):
        count += 1

        # return error message if maximum line amount was overstepped before the text fit into the maximum width
        if count > max_lines:
            return "ERROR:Alt-text is too long. Please visit www.xkcd.com to read it."

        # approximate indices for linebreaks and create list for the concrete indices
        mid = len(text) / count
        break_indices = []

        # Compute the concrete indices
        for i in range(1, count):
            idx = find_closest_index(text, round(i * mid))
            if idx is not None:
                break_indices.append(idx)
            else:
                break

        # Rebuild text with newlines at break indices
        test_text = ""
        last_idx = 0
        for b in break_indices:
            test_text += text[last_idx:b] + "\n"
            last_idx = b + 1
        test_text += text[last_idx:]

    # return processed string
    return test_text


def create_png(config, dir_path):
    """
    Creates a wallpaper image from the given config data and saves it as "wallpaper.png" in the given directory.

    This function downloads the comic's PNG-file from the URL in the config, calculates the proper scaling based on
    comic and screen size, assembles the framed comic, or an error-image for non-static comics, number and title,
    alt-text and credit to the creator on one canvas and saves it as "wallpaper.png".

    :param config: A dictionary with the comic's metadata.
                   The structure with only the for the program relevant elements is as follows:
                   {
                       "comic": {
                           "num": <int>             # Comic's number
                           "title": <str>           # Comic title
                           "img": <str>             # URL to the comic's PNG-file
                           "alt": <str>             # Alt-text
                           "extra_parts": <dict>     # Only included in non-static comics
                       }
                   }
    :param dir_path: Valid directory path to save the "wallpaper.png" in. Should be the program's root directory.
    :return: None. The resulting png is directly saved as "wallpaper.png" in the directory passed as "dir_path".
    """

    # prepare variables with values from config to assemble the wallpaper from
    comic_config = config["comic"]
    img_data = requests.get(comic_config["img"], timeout=5).content
    num = comic_config["num"]
    title = comic_config["title"]
    title_text = str(num) + ": " + title
    img = Image.open(BytesIO(img_data))
    alt = comic_config["alt"]
    padding = 0.95

    # use tkinter to get screen width and height
    tk = tkinter.Tk()
    tk.withdraw()
    screen_width, screen_height = tk.winfo_screenwidth(), tk.winfo_screenheight()
    tk.destroy()

    # set variable for max width and height
    max_width = 2 * screen_width // 3
    max_height = 2 * screen_height // 3

    # load fonts
    title_font = ImageFont.truetype(dir_path + "src/Evogria.otf", screen_height // 16)
    alt_font = ImageFont.truetype(dir_path + "src/LiberationSans-Regular.ttf", screen_height // 40)

    # replace comic and alt-text if comic is non-static
    if comic_config.get("extra_parts"):
        err_pic = Image.new(mode="RGB", size=(max_width, max_height), color=(255, 255, 255))
        err_draw = ImageDraw.Draw(err_pic)
        err_draw.text(
            (screen_width // 25, screen_height // 4),
            'It appears this comic is non-static.\nPlease visit www.xkcd.com to enjoy it.',
            (0, 0, 0),
            font_size=screen_height // 16)
        img = err_pic
        alt = ""

    # create wallpaper background
    wallpaper = Image.new(mode="RGB", size=(screen_width, screen_height), color=(0, 0, 0))
    draw = ImageDraw.Draw(wallpaper)

    # set height and width for the image depending on comic to screen size ratio
    if max_width / (img.width / img.height) <= max_height:
        width = max_width
        height = int(max_width / (img.width / img.height))
    else:
        width = int(max_height * (img.width / img.height))
        height = max_height

    # draw background for the comic on wallpaper
    draw.rounded_rectangle(
        ((screen_width - width) // 2, screen_height * 45 // 96 - height // 2, width + (screen_width - width) // 2,
         height + screen_height * 45 // 96 - height // 2),
        radius=width // 64,
        fill=(255, 255, 255))

    # calculate padding to have the comic background create an even framing around the comic
    padded_width = width - min(width - padding * width, height - padding * height)
    padded_height = height - min(width - padding * width, height - padding * height)

    # resize comic
    img = img.resize((int(padded_width), int(padded_height)), Image.Resampling.LANCZOS)

    # paste comi onto wallpaper
    wallpaper.paste(
        img,
        (int((screen_width - width) // 2 + (width - padded_width) // 2),
         int(screen_height * 45 // 96 - height // 2 + (height - padded_height) // 2)))

    # adapt title font font-size if title is too long
    if title_font.getlength(title_text) > max_width:
        title_font = ImageFont.truetype(
            dir_path + "src/Evogria.otf",
            ((screen_height // 16) * 2 * screen_width) // (3 * title_font.getlength(title_text)))

    # draw title text onto wallpaper
    draw.text(
        (
            (screen_width - title_font.getlength(title_text)) // 2,
            screen_height * 5 // 96 - (title_font.getbbox(title_text)[3] - title_font.getbbox(title_text)[1]) // 2),
        title_text,
        (255, 255, 255),
        font=title_font)

    # draw alt text onto wallpaper using alt_break helper function to break the text into multiple lines if necessary
    draw.multiline_text(
        (screen_width // 2, 80 * screen_height // 96 - (alt_font.getbbox(alt)[3] - alt_font.getbbox(alt)[1]) // 2),
        alt_break(alt, alt_font, 2 * screen_width // 3),
        font=alt_font,
        fill=(255, 255, 255),
        align="center",
        anchor="ma",
        spacing=screen_height // 80
    )

    # add credit text to the wallpaper
    draw.text(
        (screen_width // 1.45, screen_height // 1.025),
        'This comic and the associated text are intellectual property of www.xkcd.com.',
        (155, 155, 155),
        font_size=screen_height // 64)

    # save finished wallpaper to given directory
    wallpaper.save(dir_path + "/wallpaper.png")
    print("Wallpaper created.")
