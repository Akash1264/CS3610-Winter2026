from ButtonsApp.DirectionClass import Direction

'''Control button (Up / Down / Left / Right).
It only knows the subject (EventProcessor) and its own direction;
on click it asks the subject to notify all subscribers.'''


class ControlButton:

    def __init__(self, direction: Direction, event_processor, widget=None):
        self.direction = direction
        self.event_processor = event_processor
        self.widget = widget

    def click(self) -> None:
        self.event_processor.notify(self.direction)
