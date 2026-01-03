########################################################################################################################
# Crossfade
# Version 2026.01.02
########################################################################################################################
# Copyright (c) 2026 Orobas
# https://www.orobas.com.au

from ai.model import Model
from ai.script import Script
from sys import argv
from system import input_option, input_string
from system.settings import Settings

class Crossfade:
    """
    Crossfade application.
    """

    # region Globals

    __blank = "No response provided."
    """
    Default message for blank responses from the AI model.
    """

    # endregion

    # region Constructors

    def __init__(self, clean: bool = False, debug: bool = True) -> None:
        """
        Create a new instance of the crossfade application.
        :param clean: True to download a new copy of the AI model; otherwise, false.
        :param debug: True to enable debugging; otherwise, false.
        """

        self.__debug = debug
        self.__settings = Settings(self.__debug)
        self.__model = Model(self.__settings, clean, self.__debug)

    # endregion

    # region Methods

    def loop(self) -> None:
        """
        Loop the main menu.
        """

        while True:
            _, option = input_option([
                "General Query",
                "Scene Feedback",
                "Finish Scene",
                "Extend Scene",
                "Shorten Scene",
                "Exit",
            ])

            if option == "General Query":
                prompt = input_string("Query", False)
                print(self.__model.query_one(prompt))
            elif option == "Scene Feedback":
                script = Script(self.__settings, self.__model, debug=self.__debug)
                scene = script.select()
                response = script.feedback(scene)
                print(response if response else self.__blank)
            elif option == "Finish Scene":
                script = Script(self.__settings, self.__model, debug=self.__debug)
                scene = script.select()
                response = script.finish(scene)
                print(response if response else self.__blank)
            elif option == "Extend Scene":
                script = Script(self.__settings, self.__model, debug=self.__debug)
                scene = script.select()
                response = script.extend(scene)
                print(response if response else self.__blank)
            elif option == "Shorten Scene":
                script = Script(self.__settings, self.__model, debug=self.__debug)
                scene = script.select()
                response = script.shorten(scene)
                print(response if response else self.__blank)
            elif option == "Exit":
                del self.__model
                break

    # endregion

if __name__ == "__main__":
    Crossfade("clean" in argv, "debug" in argv).loop()
