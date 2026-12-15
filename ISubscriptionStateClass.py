from abc import ABC, abstractmethod

'''STATE interface (State pattern).
Declares every behaviour of a regular button that depends on its
subscription status. The context (RegularButton) delegates to it.'''


class ISubscriptionState(ABC):

    @property
    @abstractmethod
    def label(self) -> str:          # text shown on the button
        pass

    @abstractmethod
    def click(self, button) -> None:  # user clicked the regular button
        pass

    @abstractmethod
    def handle_event(self, button, direction) -> None:  # a direction event arrived
        pass
