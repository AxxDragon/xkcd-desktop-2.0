# 🖥️ xkcd-Desktop 2.0

A **system-agnostic automated wallpaper generator** that fetches a comic and its metadata from the [xkcd.com](https://xkcd.com) API (the current by default), creates a custom wallpaper featuring the comic, its number, title, and alt-text, and sets it as your desktop background.

This project was built as part of a Python beginners course preparing for the PCEP and demonstrates:

* Creating modules and functions
* Working with APIs and JSON data
* Basic image manipulation using Pillow (PIL)
* File I/O and configuration management

---

## 📸 Preview

**Example - wallpaper.png:**

![Example wallpaper output](img/wallpaper_readme.png)

---

## 🧩 Project Structure

```
xkcd-desktop/
├── main.py                       # Main program entry point
├── create_png.py                 # Generates the wallpaper image
├── set_wallp.py                  # Third-party module to set wallpapers (cross-platform)
├── Evogria.otf                   # Font for comic titles
├── LiberationSans-Regular.ttf    # Font for alt-text
├── config.json                   # Automatically generated config file
├── wallpaper.png                 # Automatically generated wallpaper image
└── README.md                     # Project documentation
```

---

## 🚀 How It Works

1. The program connects to the [xkcd API](https://xkcd.com/json.html) and fetches metadata for the latest(or specified) comic.
2. The data is used to assemble a wallpaper that includes:

   * Comic number and title at the top
   * The comic itself within a white rounded frame
   * The alt-text neatly formatted below the comic
   * Credits to xkcd.com at the bottom right
3. The wallpaper is saved as `wallpaper.png` and automatically set as your desktop background.

**Example - Successful program output:**

![Successful program output](img/successful_console_output.png)

---

## 🛠️ Installation and Usage

### Requirements
All dependencies are included in the Anaconda3 distribution.

* Python 3.8+
* Pillow (`PIL`)
* Requests
* Tkinter (usually included with Python)

### Steps

1. Download and install the latest version of the anaconda distribution from the official anaconda website [anaconda.com](https://www.anaconda.com/download).


2. Run the main program:

```bash
python3 main.py
```

The program will:

* Download the latest xkcd comic
* Generate a wallpaper image (`wallpaper.png`)
* Set it as your desktop wallpaper

---

## ⚙️ Configuration

To create and set the wallpaper of a specific comic, instead of the current one, change the url variable in line 39 of main.py to include the comics number.

Example:
To create the wallpaper of comic #353 change

```bash
url = "https://xkcd.com/info.0.json"
```

to

```bash
url = "https://xkcd.com/353/info.0.json"
```

and run the program.

A file named `config.json` will be automatically created in the program’s directory after the first run. It stores the metadata of the last downloaded comic.

If you delete `config.json`, or it gets corrupted, a new one will be created automatically on the next run.

---

## 🧠 Key Components

### `main.py`

The entry point that:

* Fetches comic data via the xkcd API
* Checks and updates the local configuration (`config.json`)
* Triggers wallpaper generation (`create_png.py`)
* Sets the wallpaper via the platform-agnostic helper (`set_wallp.py`)

### `create_png.py`

Generates a wallpaper using:

* Pillow for image creation and text rendering
* A helper function (`alt_break()`) to intelligently wrap alt-text to fit within a defined width

### `set_wallp.py`

A third-party module (with included credits) used to set wallpapers on:

* Windows
* macOS
* Linux (Gnome, KDE, XFCE, etc.)

---

## 🧾 Example Output

Example metadata fetched from the xkcd API:

```json
{
    "month": "12",
    "num": 353,
    "link": "",
    "year": "2007",
    "news": "",
    "safe_title": "Python",
    "transcript": "[[ Guy 1 is talking to Guy 2, who is floating in the sky ]]\nGuy 1: You're flying! How?\nGuy 2: Python!\nGuy 2: I learned it last night! Everything is so simple!\nGuy 2: Hello world is just 'print \"Hello, World!\" '\nGuy 1: I dunno... Dynamic typing? Whitespace?\nGuy 2: Come join us! Programming is fun again! It's a whole new world up here!\nGuy 1: But how are you flying?\nGuy 2: I just typed 'import antigravity'\nGuy 1: That's it?\nGuy 2: ...I also sampled everything in the medicine cabinet for comparison.\nGuy 2: But i think this is the python.\n{{ I wrote 20 short programs in Python yesterday.  It was wonderful.  Perl, I'm leaving you. }}",
    "alt": "I wrote 20 short programs in Python yesterday.  It was wonderful.  Perl, I'm leaving you.",
    "img": "https://imgs.xkcd.com/comics/python.png",
    "title": "Python",
    "day": "5"
}
```

This data is used to generate the wallpaper dynamically.

---

## 🧹 Error Handling

* **Cant reach URL:** prints `Connection Error!` and exits.
* **Comic already set as wallpaper:** prints `Current comic already set as wallpaper.` and exits.
* **Corrupted or missing config file:** recreates a fresh configuration.
* **Non-static comic:** displays a small explanatory image (and alt-text removed).
* **Alt-text too long:** displays an alt-text error message instead.

**Example - Connection error output:**

![Connection error output](img/connection_error.png)

**Example - Comic already set:**

![Comic already set](img/already_set.png)

**Example - Non-static comic:**

![Non-static comic](img/nonstatic.png)

---

## 📚 Credits

* Comics and metadata © [xkcd.com](https://xkcd.com) by Randall Munroe
* Wallpaper setting functionality from the third-party module `set_wallp.py` (credits included within file)
* Fonts:

  * *Evogria* (for titles)
  * *Liberation Sans* (for alt-text)

---

## 🧑‍💻 Author

Created by Finn Hößler, October 2025.

---

## 🖼️ License

This project is for educational use only.
Do not redistribute xkcd comics without permission from [xkcd.com](https://xkcd.com/license.html).
