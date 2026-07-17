from enum import Enum


class DeploymentMode(str, Enum):

    GENERATE = "GENERATE"

    DEPLOY = "DEPLOY"

    GENERATE_AND_DEPLOY = "GENERATE_AND_DEPLOY"
