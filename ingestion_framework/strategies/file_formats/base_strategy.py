from abc import ABC, abstractmethod


class FileFormatStrategy(ABC):

    @abstractmethod
    def build_select_columns(self, schema):
        pass
