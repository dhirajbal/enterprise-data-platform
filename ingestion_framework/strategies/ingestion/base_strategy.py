from abc import ABC, abstractmethod


class IngestionStrategy(ABC):

    @abstractmethod
    def generators(self):
        pass
