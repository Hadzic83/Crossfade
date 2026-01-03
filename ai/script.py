########################################################################################################################
# Crossfade > AI > Script
# Version 2026.01.02
########################################################################################################################
# Copyright (c) 2026 Orobas
# https://www.orobas.com.au

from ai.model import Model
from system import input_file, input_integer, input_option, input_string
from system.settings import Settings
from typing import List, Optional, Tuple
from xml.etree import ElementTree
from zipfile import ZipFile

class Script:
    """
    Script loader.
    """

    # region Globals

    __intermediary = "document.xml"
    """
    Script content file name.
    """

    __untitled = "UNTITLED SCENE"
    """
    Default scene title.
    """

    # endregion

    # region Constructors

    def __init__(self, settings: Settings, model: Model, path: str = None, debug: bool = True) -> None:
        """
        Create a new instance of the script loader.
        :param settings: Application settings.
        :param model: AI model.
        :param path: Path to the script, or none to prompt the user.
        :param debug: True to enable debugging; otherwise, false.
        """

        if path is None:
            path = input_file("Fade In Script Path", True)

        self.__path = path

        with ZipFile(self.__path, "r") as source:
            if self.__intermediary in source.namelist():
                data = source.read(self.__intermediary).decode("utf-8")
                self.__data = ElementTree.fromstring(data)

        self.__settings = settings
        self.__model = model

        if debug:
            print(f"DEBUG SCRIPT: {str(self)}\n{ElementTree.tostring(self.__data, encoding="unicode")}\n\n{repr(self)}")

    # endregion

    # region Overrides

    def __repr__(self) -> str:
        """
        Gets a debugging representation of the current instance.
        :return: A debugging representation of the current instance.
        """

        return "\n".join(scene[1] for scene in self.scenes)

    def __str__(self) -> str:
        """
        Gets a string representation of the current instance.
        :return: A string representation of the current instance.
        """

        return self.__path

    # endregion

    # region Properties

    @property
    def scenes(self) -> List[Tuple[str, str]]:
        """
        Gets a list of all scene titles and content (content also includes the title).
        :return: A list of all scene titles and content.
        """

        paragraphs = self.__data.find("paragraphs")
        scenes = []

        if paragraphs:
            title = ""
            scene = ""

            for paragraph in paragraphs.findall("para"):
                style = paragraph.find("style")
                # noinspection SpellCheckingInspection
                scheme = style.get("basestyle") if style is not None else None
                content = paragraph.find("text")
                text = content.text.strip() if content is not None and content.text is not None else ""

                if scheme in self.__settings.script_heading_tags + self.__settings.script_scene_tags:
                    if title or scene:
                        scenes.append([title, scene])

                    title = text.upper()
                    scene = f"{text.upper()}\n"
                else:
                    if not title:
                        title = self.__untitled
                        scene = f"{self.__untitled}\n"

                    if scheme in self.__settings.script_action_tags:
                        scene += f"\n{text}\n"
                    elif scheme in self.__settings.script_character_tags:
                        scene += f"\n{text.upper()}\n"
                    elif scheme in self.__settings.script_dialogue_tags:
                        scene += f"{text}\n"
                    elif scheme in self.__settings.script_normal_tags:
                        scene += f"{text}\n"
                    elif scheme in self.__settings.script_parenthetical_tags:
                        scene += f"({text})\n"
                    elif scheme in self.__settings.script_shot_tags:
                        scene += f"\n{text.upper()}\n"
                    elif scheme in self.__settings.script_transition_tags:
                        scene += f"\n{text.upper()}\n"
                    else:
                        raise ValueError

            if title or scene:
                scenes.append([title, scene])

        return scenes

    # endregion

    # region Methods

    # noinspection DuplicatedCode
    def extend(self, scene: int) -> Optional[str]:
        """
        Extend the specified scene.
        :param scene: Zero-based scene index.
        :return: The extended scene.
        """

        maximum_tokens = self.__settings.model_context
        query_tokens = self.__model.count(self.__settings.query_extend_scene)
        content = self.scenes[scene][1]
        content_tokens = self.__model.count(content)
        summaries = "N/A"
        request_response_tokens = int((maximum_tokens - (query_tokens + content_tokens)) / 2)
        start = 0

        for start in range(scene):
            summary_tokens = int(request_response_tokens / (scene - start))

            if summary_tokens > 0:
                summaries = self.summaries(summary_tokens, start, scene)
                break

        minutes = input_integer("Extend by Minutes", 1)
        prompt = self.__settings.query_extend_scene\
                .replace("{minutes}", str(minutes))\
                .replace("{summary}", "\n\n".join(summaries[start:scene]))\
                .replace("{scene}", self.scenes[scene][1])
        return self.__model.query_fit(prompt, request_response_tokens)

    # noinspection DuplicatedCode
    def feedback(self, scene: int) -> Optional[str]:
        """
        Obtain feedback the specified scene.
        :param scene: Zero-based scene index.
        :return: The scene feedback.
        """

        maximum_tokens = self.__settings.model_context
        query_tokens = self.__model.count(self.__settings.query_scene_feedback)
        content = self.scenes[scene][1]
        content_tokens = self.__model.count(content)
        summaries = "N/A"
        request_response_tokens = int((maximum_tokens - (query_tokens + content_tokens)) / 2)
        start = 0

        for start in range(scene):
            summary_tokens = int(request_response_tokens / (scene - start))

            if summary_tokens > 0:
                summaries = self.summaries(summary_tokens, start, scene)
                break

        prompt = self.__settings.query_scene_feedback\
                .replace("{summary}", "\n\n".join(summaries[start:scene]))\
                .replace("{scene}", self.scenes[scene][1])
        return self.__model.query_fit(prompt, request_response_tokens)

    # noinspection DuplicatedCode
    def finish(self, scene: int) -> Optional[str]:
        """
        Finish the specified scene.
        :param scene: Zero-based scene index.
        :return: The finished scene.
        """

        maximum_tokens = self.__settings.model_context
        query_tokens = self.__model.count(self.__settings.query_finish_scene)
        content = self.scenes[scene][1]
        content_tokens = self.__model.count(content)
        summaries = "N/A"
        request_response_tokens = int((maximum_tokens - (query_tokens + content_tokens)) / 2)
        start = 0

        for start in range(scene):
            summary_tokens = int(request_response_tokens / (scene - start))

            if summary_tokens > 0:
                summaries = self.summaries(summary_tokens, start, scene)
                break

        minutes = input_integer("Target Minutes", 1)
        objective = input_string("Scene Objective", False)
        prompt = self.__settings.query_finish_scene\
                .replace("{minutes}", str(minutes))\
                .replace("{objective}", objective)\
                .replace("{summary}", "\n\n".join(summaries[start:scene]))\
                .replace("{scene}", self.scenes[scene][1])
        return self.__model.query_fit(prompt, request_response_tokens)

    def select(self) -> int:
        """
        Prompt the user to select a scene.
        :return: The zero-based index of the selected scene.
        """

        return input_option(self.summaries())[0]

    # noinspection DuplicatedCode
    def shorten(self, scene: int) -> Optional[str]:
        """
        Shorten the specified scene.
        :param scene: Zero-based scene index.
        :return: The shortened scene.
        """

        maximum_tokens = self.__settings.model_context
        query_tokens = self.__model.count(self.__settings.query_shorten_scene)
        content = self.scenes[scene][1]
        content_tokens = self.__model.count(content)
        summaries = "N/A"
        request_response_tokens = int((maximum_tokens - (query_tokens + content_tokens)) / 2)
        start = 0

        for start in range(scene):
            summary_tokens = int(request_response_tokens / (scene - start))

            if summary_tokens > 0:
                summaries = self.summaries(summary_tokens, start, scene)
                break

        minutes = input_integer("Shorten by Minutes", 1)
        prompt = self.__settings.query_shorten_scene\
                .replace("{minutes}", str(minutes))\
                .replace("{summary}", "\n\n".join(summaries[start:scene]))\
                .replace("{scene}", self.scenes[scene][1])
        return self.__model.query_fit(prompt, request_response_tokens)

    def summaries(self, maximum_size: int = 0, start: int = None, finish: int = None) -> List[str]:
        """
        Gets a list of all scene summaries.
        :param maximum_size: Maximum token size of the response, or zero for no limit.
        :param start: Starting scene (all scenes before it will have blank summaries).
        :param finish: Finishing scene (this scene, and all scenes after it, will have blank summaries).
        :return: A list of all scene summaries.
        """

        summaries = []

        for index in range(len(self.scenes)):
            if start is not None and index < start:
                summaries.append("")
            elif finish is not None and index >= finish:
                summaries.append("")
            else:
                _, scene = self.scenes[index]
                prompt = self.__settings.query_summarise_scene.replace("{scene}", scene)
                summary = self.__model.query_fit(prompt, maximum_size)\
                        if maximum_size > 0 else self.__model.query_one(prompt)
                summaries.append(summary.replace("\n", "  ") if summary is not None else "")

        return summaries

    # endregion
