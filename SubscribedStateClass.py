from ButtonsApp.ISubscriptionStateClass import ISubscriptionState

'''CONCRETE STATE: Subscribed.
- click        -> detach from the EventProcessor, switch to UnsubscribedState
- handle_event -> move in the received direction'''


class SubscribedState(ISubscriptionState):

    @property
    def label(self) -> str:
        return "Subscribed"

    def click(self, button) -> None:
        from ButtonsApp.UnsubscribedStateClass import UnsubscribedState
        button.event_processor.detach(button)
        button.set_state(UnsubscribedState())

    def handle_event(self, button, direction) -> None:
        button.move(direction)
