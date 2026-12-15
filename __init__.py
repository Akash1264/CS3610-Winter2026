"""ButtonsApp - CS3610 Final: Observer + State combination.

Observer: ISubject, IObserver, EventProcessor (concrete subject), RegularButton (concrete observer)
State   : ISubscriptionState, SubscribedState, UnsubscribedState; RegularButton is the State Context
Other   : Direction (enum), ControlButton (Up/Down/Left/Right - triggers EventProcessor.notify)
"""
