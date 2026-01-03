########################################################################################################################
# Crossfade > AI > Model
# Version 2026.01.02
########################################################################################################################
# Copyright (c) 2026 Orobas
# https://www.orobas.com.au

from llama_cpp import Llama
from llama_cpp.llama_types import ChatCompletionRequestSystemMessage, ChatCompletionRequestUserMessage
from os.path import join as path_join
from system import application_data, terminal_download
from system.settings import Settings
from tiktoken import get_encoding as token_encoding
from typing import List, Optional

class Model:
    """
    AI model.
    """

    # region Constructors

    def __init__(self, settings: Settings, clean: bool = False, debug: bool = True) -> None:
        """
        Create a new instance of the AI model.
        :param settings: Application settings.
        :param clean: True to download a new copy of the AI model; otherwise, false.
        :param debug: True to enable debugging; otherwise, false.
        """

        self.__debug = debug
        self.__settings = settings
        terminal_download(self.__settings.model_url, str(self), clean)

        if self.__debug:
            print(f"DEBUG MODEL: {str(self)}")

        self.__model = Llama(
            model_path = str(self),
            n_gpu = -1,
            n_ctx = self.__settings.model_context,
            verbose = self.__debug,
        )

    def __del__(self) -> None:
        """
        Destroy this instance of the AI model.
        """

        self.__model.close()

    # endregion

    # region Overrides

    def __str__(self) -> str:
        """
        Gets a string representation of the current instance.
        :return: A string representation of the current instance.
        """

        return path_join(application_data(), self.__settings.model_file)

    # endregion

    # region Methods

    @staticmethod
    def count(text: str) -> int:
        """
        Count the number of tokens in a string.
        :param text: String to be counted.
        :return: The number of tokens in the string.
        """

        tokeniser = token_encoding("cl100k_base")
        return len(tokeniser.encode(text))

    def query(self, prompt: str) -> List[str]:
        """
        Query the model.
        :param prompt: Prompt.
        :return: List of responses.
        """

        print("Please wait...")

        if self.__debug:
            print(f"DEBUG QUERY: {prompt}")

        response = self.__model.create_chat_completion(
            messages = [
                ChatCompletionRequestSystemMessage(role="system", content=self.__settings.model_role),
                ChatCompletionRequestUserMessage(role="user", content=prompt),
            ],
        )

        return [choice["message"]["content"] for choice in response["choices"]] if "choices" in response else []

    def query_fit(self, prompt: str, maximum_size: int) -> Optional[str]:
        """
        Query the model and fit the response within a specified number of tokens.
        :param prompt: Prompt.
        :param maximum_size: Maximum token size of the response.
        :return: First response, or none if no response provided by the model.
        """

        count = Model.count(prompt)
        context = self.__settings.model_context

        if context - count > 0:
            if (context - count) - maximum_size >= 0:
                return self.query_one(
                    self.__settings.query_token_limit
                        .replace("{maximum_size}", str(maximum_size))
                        .replace("{prompt}", prompt)
                )
            else:
                return self.query_one(self.__settings.query_token_limit
                        .replace("{maximum_size}", str(context - count))
                        .replace("{prompt}", prompt)
                )
        else:
            return None

    def query_one(self, prompt: str) -> Optional[str]:
        """
        Query the model.
        :param prompt: Prompt.
        :return: First response, or none if no response provided by the model.
        """

        responses = self.query(prompt)
        return responses[0] if responses else None

    # endregion
