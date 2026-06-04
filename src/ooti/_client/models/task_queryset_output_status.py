from enum import Enum


class TaskQuerysetOutputStatus(str, Enum):
    BLOCKED = "blocked"
    CANCELED = "canceled"
    DONE = "done"
    IN_PROGRESS = "in_progress"
    NOT_STARTED = "not_started"
    REVIEW = "review"
    SOMEDAY = "someday"
    UP_NEXT = "up_next"

    def __str__(self) -> str:
        return str(self.value)
