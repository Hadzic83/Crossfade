########################################################################################################################
# Crossfade > System > Settings
# Version 2026.01.02
########################################################################################################################
# Copyright (c) 2026 Orobas
# https://www.orobas.com.au

from json import dumps as json_dumps, load as json_load, JSONDecodeError
from os.path import join as path_join
from system import application_data
from typing import List

class Settings:
    """
    Application settings.
    """

    # region Globals

    __file = "settings.json"
    """
    Application settings file name.
    """

    # endregion

    # region Constructors

    def __init__(self, debug: bool = True) -> None:
        """
        Create a new instance of the application settings.
        :param debug: True to enable debugging; otherwise, false.
        """

        try:
            with open(str(self)) as file:
                self.__data = json_load(file)
        except (JSONDecodeError, OSError):
            self.__data = {}

        if debug:
            print(f"DEBUG SETTINGS: {str(self)}\n{repr(self)}")

    # endregion

    # region Overrides

    def __repr__(self) -> str:
        """
        Gets a debugging representation of the current instance.
        :return: A debugging representation of the current instance.
        """

        return json_dumps(self.__data, indent=2)

    def __str__(self) -> str:
        """
        Gets a string representation of the current instance.
        :return: A string representation of the current instance.
        """

        return path_join(application_data(), self.__file)

    # endregion

    # region Properties

    @property
    def model_context(self) -> int:
        """
        Gets the model context (total number of tokens for the combined request and response) application setting.
        :return: The model context.
        """

        return self.get_integer("Model", "Context")

    @property
    def model_file(self) -> str:
        """
        Gets the model file application setting.
        :return: The model file.
        """

        return self.get_string("Model", "File")

    @property
    def model_role(self) -> str:
        """
        Gets the model role application setting.
        :return: The model role.
        """

        return self.get_string("Model", "Role")

    @property
    def model_url(self) -> str:
        """
        Gets the model URL application setting.
        :return: The model URL.
        """

        return self.get_string("Model", "URL")

    # noinspection GrazieInspection
    @property
    def query_extend_scene(self) -> str:
        """
        Gets the extend scene query application setting (placeholders: {minutes}, {summary} and {scene}).
        :return: The extend scene query.
        """

        return self.get_string("Query", "Extend Scene")

    @property
    def query_finish_scene(self) -> str:
        """
        Gets the finish scene query application setting (placeholders: {minutes}, {objective}, {summary} and {scene}).
        :return: The finish scene query.
        """

        return self.get_string("Query", "Finish Scene")

    @property
    def query_scene_feedback(self) -> str:
        """
        Gets the scene feedback query application setting (placeholders: {summary} and {scene}).
        :return: The scene feedback query.
        """

        return self.get_string("Query", "Scene Feedback")

    @property
    def query_shorten_scene(self) -> str:
        """
        Gets the shorten scene query application setting (placeholders: {minutes}, {summary} and {scene}).
        :return: The shorten scene query.
        """

        return self.get_string("Query", "Shorten Scene")

    @property
    def query_summarise_scene(self) -> str:
        """
        Gets the summarise scene query application setting (placeholders: {scene}).
        :return: The summarise scene query.
        """

        return self.get_string("Query", "Summarise Scene")

    @property
    def query_token_limit(self) -> str:
        """
        Gets the token limit query application setting (placeholders: {maximum_size} and {prompt}).
        :return: The token limit query.
        """

        return self.get_string("Query", "Token Limit")

    @property
    def script_action_tags(self) -> List[str]:
        """
        Gets the script action tags application setting.
        :return: The script action tags.
        """

        return self.get_list("Script", "Action Tags", ["Action"])

    @property
    def script_character_tags(self) -> List[str]:
        """
        Gets the script character tags application setting.
        :return: The script character tags.
        """

        return self.get_list("Script", "Character Tags", ["Character"])

    @property
    def script_dialogue_tags(self) -> List[str]:
        """
        Gets the script dialogue tags application setting.
        :return: The script dialogue tags.
        """

        return self.get_list("Script", "Dialogue Tags", ["Dialogue"])

    @property
    def script_heading_tags(self) -> List[str]:
        """
        Gets the script heading tags application setting.
        :return: The script heading tags.
        """

        return self.get_list("Script", "Heading", ["Heading"])

    @property
    def script_normal_tags(self) -> List[str]:
        """
        Gets the script normal tags application setting.
        :return: The script normal tags.
        """

        return self.get_list("Script", "Normal Tags", ["Normal Text"])

    @property
    def script_parenthetical_tags(self) -> List[str]:
        """
        Gets the script parenthetical tags application setting.
        :return: The script parenthetical tags.
        """

        return self.get_list("Script", "Parenthetical Tags", ["Parenthetical"])

    @property
    def script_scene_tags(self) -> List[str]:
        """
        Gets the script scene tags application setting.
        :return: The script scene tags.
        """

        return self.get_list("Script", "Scene Tags", ["Scene Heading"])

    @property
    def script_shot_tags(self) -> List[str]:
        """
        Gets the script shot tags application setting.
        :return: The script shot tags.
        """

        return self.get_list("Script", "Shot Tags", ["Shot"])

    @property
    def script_transition_tags(self) -> List[str]:
        """
        Gets the script transition tags application setting.
        :return: The script transition tags.
        """

        return self.get_list("Script", "Transition Tags", ["Transition"])

    # endregion

    # region Methods

    def get_integer(self, category: str, key: str, default: int = None) -> int:
        """
        Gets an application setting as an integer.
        :param category: Setting category.
        :param key: Setting key.
        :param default: Default value if not set, or none to raise an exception.
        :return: Application setting as an integer.
        """

        try:
            value = int(self.__data[category][key])

            if not isinstance(value, int):
                raise ValueError

            return value
        except (KeyError, ValueError):
            if not default:
                raise NotImplementedError

            return default

    def get_list(self, category: str, key: str, default: List[str] = None) -> List[str]:
        """
        Gets an application setting as a list of strings.
        :param category: Setting category.
        :param key: Setting key.
        :param default: Default value if not set, or none to raise an exception.
        :return: Application setting as a list of strings.
        """

        try:
            value = self.__data[category][key]

            if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
                raise ValueError

            return value
        except KeyError:
            if not default:
                raise NotImplementedError

            return default

    def get_string(self, category: str, key: str, default: str = None) -> str:
        """
        Gets an application setting as a string.
        :param category: Setting category.
        :param key: Setting key.
        :param default: Default value if not set, or none to raise an exception.
        :return: Application setting as a string.
        """

        try:
            value = self.__data[category][key]

            if not isinstance(value, str):
                raise ValueError

            return value
        except KeyError:
            if not default:
                raise NotImplementedError

            return default

    # endregion
