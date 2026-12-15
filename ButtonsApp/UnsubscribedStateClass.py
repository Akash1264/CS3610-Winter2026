from ButtonsApp.ISubscriptionStateClass import ISubscriptionState

'''CONCRETE STATE: Unsubscribed.
- click        -> attach to the EventProcessor, switch to SubscribedState
- handle_event -> ignore (defensive: should not receive events at all)'''


class UnsubscribedState(ISubscriptionState):

    @property
    def label(self) -> str:
        return "Unsubscribed"

    def click(self, button) -> None:
        from ButtonsApp.SubscribedStateClass import SubscribedState
        button.event_processor.attach(button)
        button.set_state(SubscribedState())

    def handle_event(self, button, direction) -> None:
        pass
