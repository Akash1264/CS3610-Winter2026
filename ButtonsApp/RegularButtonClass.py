from ButtonsApp.IObserverClass import IObserver
from ButtonsApp.ISubscriptionStateClass import ISubscriptionState
from ButtonsApp.UnsubscribedStateClass import UnsubscribedState

'''RegularButton plays TWO roles:
  * CONCRETE OBSERVER (Observer pattern): update() receives direction events
  * CONTEXT (State pattern): holds the current ISubscriptionState and delegates
    click() / update() to it, so there is no if/else on "is subscribed".
The optional "widget" is the GUI widget (tkinter Button); without it the
class works headless (used by the console test).'''


class RegularButton(IObserver):
    STEP = 10  # pixels per move

    def __init__(self, name: str, x: int, y: int, event_processor,
                 widget=None, initial_state: ISubscriptionState = None):
        self.name = name
        self.x, self.y = x, y
        self.event_processor = event_processor
        self.widget = widget
        self._state = None
        self.set_state(initial_state or UnsubscribedState())

    # ----- State context -----
    def set_state(self, state: ISubscriptionState) -> None:
        self._state = state
        self._refresh_view()

    @property
    def state(self) -> ISubscriptionState:
        return self._state

    def click(self) -> None:           # user clicked this regular button
        self._state.click(self)

    # ----- Observer -----
    def update(self, direction) -> None:
        self._state.handle_event(self, direction)

    # ----- behaviour used by the states -----
    def move(self, direction) -> None:
        self.x += direction.dx * self.STEP
        self.y += direction.dy * self.STEP
        self._refresh_view()

    @property
    def label(self) -> str:
        return f"{self.name}: {self._state.label}"

    def _refresh_view(self) -> None:
        if self.widget is not None:
            self.widget.config(text=self.label)
            self.widget.place(x=self.x, y=self.y)

    def __str__(self) -> str:
        return f"{self.label} @ ({self.x}, {self.y})"
