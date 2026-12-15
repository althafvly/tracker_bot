from abc import ABC, abstractmethod
from typing import List, Optional, Set, Tuple

class BaseTracker(ABC):
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    async def fetch_new_updates(self, saved_tags: Set[str]) -> List[Tuple[str, Optional[str]]]:
        """
        Fetches new updates.
        Returns a list of tuples: (unique_key, notification_message)
        A message of None saves the key without sending a notification.
        """
        pass
