CS3610 Final Exam - Movable Buttons

Patterns used: Observer and State

TASK 1 - 
Why Observer:
The Observer pattern is used when one object needs to notify many other objects automatically when something happens, and the objects that receive the notification can change at runtime. In this task, when the user clicks Up, Down, Left or Right, the event processor has to send that event to all regular buttons that are currently registered. Buttons can register and unregister at any time by clicking on them. So the event processor is the subject and the regular buttons are the observers. Subscribing and unsubscribing is done with attach and detach, and sending the event to everyone is done with notify. The event processor does not need to know the actual button class, it only works with the observer interface, so the classes are loosely coupled.

Why State:
The State pattern is used when an object's behaviour depends on its state and the state changes at runtime, so instead of writing if/else everywhere we put each state's behaviour in its own class. In this task each regular button has two states, Subscribed and Unsubscribed, and it behaves differently in each one. When a subscribed button is clicked it unsubscribes, and when an unsubscribed button is clicked it subscribes. A subscribed button moves when it gets an event and an unsubscribed one does not. The label also changes depending on the state. With the State pattern, the button just passes the click or the event to its current state object.

Why both are needed:
Observer alone would deliver the events, but the button would still need if/else to decide what to do when clicked. State alone would handle the button's behaviour, but it would not give a way to send events to all registered buttons. So Observer handles who gets the event, and State handles how each button reacts. They connect because when a state changes, it calls attach or detach on the event processor.

Responsibilities:
ISubject - interface with attach, detach and notify.
EventProcessor - the subject. Keeps the list of registered buttons and notifies them when a control button is clicked.
IObserver - interface with the update method.
RegularButton - the observer and also the context for the State pattern. It gets update calls, keeps its current state, sends clicks and events to that state, and moves itself and updates its label.
ControlButton - the Up, Down, Left and Right buttons. When clicked they call notify on the event processor with their direction.
Direction - enum for the four directions.
ISubscriptionState - state interface with click, handle_event and label.
SubscribedState - on click it detaches the button and switches to Unsubscribed. On an event it moves the button. Label is Subscribed.
UnsubscribedState - on click it attaches the button and switches to Subscribed. On an event it does nothing. Label is Unsubscribed.

TASK 2 - 
OPEN THE final uml diagram.drawio file in draw.io website to see the class diagram or I Have attach a screenshot too (UML Diagram screenshot).

TASK 3 - 
How to run:
Open a terminal in the project folder (the folder that has app.py in it).

Windows:
cd path\to\cs3610f2026_Final_Gupta
py app.py
(or: python app.py)


