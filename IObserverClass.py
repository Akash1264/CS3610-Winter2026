from abc import ABC, abstractmethod

'''OBSERVER interface (Observer pattern).
Anything that wants to receive direction events implements update().'''


class IObserver(ABC):

    @abstractmethod
    def update(self, direction) -> None:
        pass
