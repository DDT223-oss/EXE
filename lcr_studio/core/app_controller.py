from lcr_studio.state import MeasurementState
from lcr_studio.events import EventBus
class AppController:
    def __init__(self):
        self.state = MeasurementState()
        self.events = EventBus()
