from enum import Enum


class EvolutionAction(str, Enum):

    ADD_COLUMN = "ADD_COLUMN"

    DROP_COLUMN = "DROP_COLUMN"

    MODIFY_COLUMN = "MODIFY_COLUMN"

    NO_ACTION = "NO_ACTION"
