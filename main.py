#!/usr/bin/env python3
"""
Main module for the xkcd-Desktop 2.0, a system agnostic automated wallpaper generator and setter.

It connects to the xkcd.com API, fetches comic metadata and uses that to create and set a custom wallpaper with the
comic, its number, title and alt text and credit to the original source.

Fetches the current comic by default, but can be easily adapted to fetch any existing xkcd comic.

The program prints an error message to the console and aborts, if the URL can not be reached, or the comic is already
set as wallpaper.

Directly run the code to update your wallpaper:
    $ python3 main.py
"""

import os
import requests
import sys
import json
from json import JSONDecodeError
from create_png import create_png
from set_wallp import set_wallpaper, get_desktop_environment


def main():
    """
    Main entry point for the xkcd-Desktop 2.0.

    This function fetches a comics metadata from an URL and stops the program if no connection can be established. Then
    it loads the current config, or creates a new one if no old one exists, or it is corrupted and aborts if the comic
    is already set as wallpaper. The config data is passed along with the directory path to the create_png function that
    creates the wallpaper file that is then set as wallpaper using the set_wallpaper function.

    :return: <None>     # No return value is given, program progress and error messages are printed to the console
    """

    # url to xkcd json API (current, for explicit # use "https://xkcd.com/#/info.0.json")
    url = "https://xkcd.com/info.0.json"

    # path to program directory, for access to config.json and wallpaper.png
    dir_path = os.path.dirname(os.path.realpath(__file__))

    # get the information of the current comic from the API and abort the program if not possible
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        # get json object from response
        info_json = response.json()
    except requests.exceptions.RequestException:
        print("Connection Error!")
        sys.exit(1)

    # default values for new config.json
    new_config = {"comic": info_json}
    # initially set config_data to default values
    config_data = new_config

    # check for existing config.json and quit if it's up to date, use default config if not existing, or corrupted
    try:
        with open(dir_path + "/config.json", "r") as config:
            config_data = json.load(config)
            if config_data["comic"]["num"] == info_json["num"]:
                print("Current comic already set as wallpaper.")
                sys.exit(0)
            else:
                config_data["comic"] = info_json
    except (FileNotFoundError, KeyError, JSONDecodeError, OSError):
        print("Config file not existing, or corrupted.")
        config_data = new_config

    # pass config data and directory path to the create_png function to update wallpaper.png
    create_png(config_data, dir_path)

    # write updated, or new, config file
    with open(dir_path + "/config.json", "w") as file:
        json.dump(config_data, file, indent=4)

    # use set_wallpaper function to set updated wallpaper.png as desktop wallpaper. should work system-agnostic
    try:
        set_wallpaper(dir_path + "/wallpaper.png", get_desktop_environment())
        print("Wallpaper successfully updated.")
    except Exception as e:
        print(f"Couldn't set wallpaper due to {e}.")


# standard phrase to keep program from getting executed by mistake on imports
if __name__ == "__main__":
    main()
