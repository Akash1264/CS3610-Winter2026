from abc import ABC, abstractmethod
from ButtonsApp.IObserverClass import IObserver

'''SUBJECT interface (Observer pattern): manage subscribers and notify them.'''


class ISubject(ABC):

    @abstractmethod
    def attach(self, observer: IObserver) -> None:
        pass

    @abstractmethod
    def detach(self, observer: IObserver) -> None:
        pass

    @abstractmethod
    def notify(self, direction) -> None:
        pass
