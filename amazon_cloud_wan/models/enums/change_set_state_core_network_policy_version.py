from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChangeSetStateCoreNetworkPolicyVersion(str, Enum):
    """The status of the policy version change set."""

    PENDING_GENERATION = "PENDING_GENERATION"
    FAILED_GENERATION = "FAILED_GENERATION"
    READY_TO_EXECUTE = "READY_TO_EXECUTE"
    EXECUTING = "EXECUTING"
    EXECUTION_SUCCEEDED = "EXECUTION_SUCCEEDED"
    OUT_OF_DATE = "OUT_OF_DATE"

    __str__ = str.__str__


ChangeSetStateCoreNetworkPolicyVersionOrStr: TypeAlias = Annotated[
    ChangeSetStateCoreNetworkPolicyVersion | str, open_enum_validator(ChangeSetStateCoreNetworkPolicyVersion)
]
