from ButtonsApp.ISubjectClass import ISubject
from ButtonsApp.IObserverClass import IObserver

'''CONCRETE SUBJECT (Observer pattern) - the "event-processing object".
Keeps the list of currently registered regular buttons and automatically
delivers each control-button event to all of them. It knows nothing about
the concrete button classes - only the IObserver interface.'''


class EventProcessor(ISubject):

    def __init__(self):
        self._observers: list[IObserver] = []

    def attach(self, observer: IObserver) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer: IObserver) -> None:
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self, direction) -> None:
        # iterate over a copy so an observer may (un)subscribe during notification
        for observer in list(self._observers):
            observer.update(direction)

    @property
    def observers(self):
        return tuple(self._observers)
