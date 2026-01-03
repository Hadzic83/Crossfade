########################################################################################################################
# Crossfade > System
# Version 2026.01.02
########################################################################################################################
# Copyright (c) 2026 Orobas
# https://www.orobas.com.au

from os import makedirs, remove as os_remove
from os.path import abspath, dirname, exists, isfile, join as path_join
from pathlib import Path
from requests import get as requests_get
from shutil import get_terminal_size
from subprocess import run as subprocess_run
from sys import platform
from typing import Callable, List, Tuple

def application_data() -> str:
    """
    Determines the application data directory.
    :return: The application data directory.
    """

    path = path_join(application_root(), "data")
    makedirs(path, exist_ok=True)
    return path

def application_root() -> str:
    """
    Determines the application root directory.
    :return: The application root directory.
    """

    return dirname(dirname(abspath(__file__)))

def file_delete(path: str) -> None:
    """
    Delete a file.
    :param path: File path.
    """

    try:
        os_remove(path)
    except OSError:
        pass

def file_download(source: str, destination: str, clean: bool, callback: Callable[[int, int], None]) -> None:
    """
    Download a file.
    :param source: Source path.
    :param destination: Destination path.
    :param clean: True to delete the destination file if it exists; otherwise, false.
    :param callback: Progress callback function, taking the number of downloaded bytes and total bytes as parameters.
    """

    if file_exists(destination):
        if clean:
            file_delete(destination)
        else:
            return

    download = requests_get(source, stream=True)
    download.raise_for_status()

    size = int(download.headers.get("content-length", "-1"))
    chunk_size = 1048576  # 1mb
    downloaded = 0
    callback(downloaded, size)

    with open(destination, "wb") as file:
        for chunk in download.iter_content(chunk_size=chunk_size):
            file.write(chunk)
            downloaded += len(chunk)
            callback(downloaded, size)

def file_exists(path: str) -> bool:
    """
    Determines whether a file exists.
    :param path: File path.
    :return: True if the file exists; otherwise, false.
    """

    return isfile(path)

# noinspection PyTypeChecker
def input_file(prompt: str, must_exist: bool = None, blank_allowed: bool = False) -> str:
    """
    Prompt the user to input a file path.
    :param prompt: User prompt.
    :param must_exist: True if the file must exist, false if is must not exist, or none for no requirement.
    :param blank_allowed: True if blank input is allowed (ignores must_exist); otherwise, false.
    :return: The file path input by the user.
    """

    while True:
        value = input_string(prompt, blank_allowed)

        if blank_allowed and not value:
            return value

        try:
            if Path(value).is_reserved():
                print("Invalid file name.")
                continue

            value = abspath(value)
        except (TypeError, ValueError):
            print("Invalid file path.")
            continue

        if must_exist:
            if not isfile(value):
                print("File does not exist.")
                continue
        elif must_exist is False:
            if exists(value):
                print("Path already exists.")
                continue

        return value

# noinspection PyTypeChecker
def input_integer(prompt: str, minimum: int = None, maximum: int = None, blank_default: int = None) -> int:
    """
    Prompt the user to input an integer.
    :param prompt: User prompt.
    :param minimum: Minimum value, or none for no minimum.
    :param maximum: Maximum value, or none for no maximum.
    :param blank_default: The value to use if the input is blank, or none to require a value.
    :return: The integer input by the user.
    """

    while True:
        value = input(f"{prompt}: ").strip()

        if not value:
            if blank_default is not None:
                return blank_default
            else:
                continue

        try:
            value = int(value)
        except ValueError:
            continue

        if minimum is not None and value < minimum:
            continue

        if maximum is not None and value > maximum:
            continue

        return value

def input_option(options: List[str]) -> Tuple[int, str]:
    """
    Prompt the user to select an option.
    :param options: List of options.
    :return: The zero-based index and value of the selected option.
    """

    length = len(str(len(options) + 1))
    print()

    for index in range(len(options)):
        option = str(index + 1).rjust(length, " ")
        print(f"{option}. {options[index]}")

    index = input_integer("Select an option", 1, len(options)) - 1
    return index, options[index]

def input_string(prompt: str, blank_allowed: bool = True) -> str:
    """
    Prompt the user to input a string.
    :param prompt: User prompt.
    :param blank_allowed: True if blank input is allowed; otherwise, false.
    :return: The string input by the user.
    """

    while True:
        value = input(f"{prompt}: ").strip()

        if value or blank_allowed:
            return value

def is_linux() -> bool:
    """
    Determines whether the application is running on Linux.
    :return: True if the application is running on Linux; otherwise, false.
    """

    return platform in ("linux", "linux2")

def is_macos() -> bool:
    """
    Determines whether the application is running on macOS.
    :return: True if the application is running on macOS; otherwise, false.
    """

    return platform in ("darwin",)

def is_windows() -> bool:
    """
    Determines whether the application is running on Windows.
    :return: True if the application is running on Windows; otherwise, false.
    """

    return platform in ("cygwin", "msys", "win32")

def terminal_clear() -> None:
    """
    Clear the terminal.
    """

    if is_windows():
        subprocess_run("cls")
    elif is_linux() or is_macos():
        subprocess_run("clear")
    else:
        print("\n" * terminal_height())

def terminal_download(source: str, destination: str, clean: bool) -> None:
    """
    Download a file, showing progress within the terminal.
    :param source: Source path.
    :param destination: Destination path.
    :param clean: True to delete the destination file if it exists; otherwise, false.
    """

    def __progress__(downloaded: int, size: int) -> None:
        progress = (downloaded / size) * 100 if size > 0 else (downloaded / 1024) / 1024
        value = f"{progress:.0f}%" if size > 0 else f"{progress:.0f}mb"
        print(f"\rDownload Progress: {value}", end="", flush=True)

    file_download(source, destination, clean, __progress__)

def terminal_height() -> int:
    """
    Determines the height of the terminal, in characters.
    :return: The height of the terminal, in characters.
    """

    try:
        return get_terminal_size().columns
    except OSError:
        return 24

def terminal_width() -> int:
    """
    Determines the width of the terminal, in characters.
    :return: The width of the terminal, in characters.
    """

    try:
        return get_terminal_size().lines
    except OSError:
        return 80

__all__ = [
    "application_data",
    "application_root",
    "file_delete",
    "file_download",
    "file_exists",
    "input_file",
    "input_integer",
    "input_option",
    "input_string",
    "is_linux",
    "is_macos",
    "is_windows",
    "terminal_clear",
    "terminal_download",
    "terminal_height",
    "terminal_width",
    "settings",
]
