from enum import Enum


class DifferenceType(str, Enum):

    ADDED = "ADDED"

    REMOVED = "REMOVED"

    MODIFIED = "MODIFIED"

    UNCHANGED = "UNCHANGED"
