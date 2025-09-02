from dataclasses import dataclass, field # mutable namedtuples with defaults
import uuid

@dataclass
class Task:
    title: str # using the modern coding sensibilities of mentioning
    # type of variable for readability and check for type errors
    completed: bool = False
    id: str = field(default_factory=lambda: str(uuid.uuid4())) # generates a UUID each time a Task object is created
    # field provides a default value dynamically
