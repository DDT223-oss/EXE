from collections import defaultdict
from typing import Callable, Any

class EventBus:
    def __init__(self):
        self._subs = defaultdict(list)
    def subscribe(self, topic: str, fn: Callable[[Any], None]):
        self._subs[topic].append(fn)
    def publish(self, topic: str, data: Any = None):
        for fn in self._subs[topic]:
            fn(data)
