from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodePeeringError(str, Enum):
    """The error code for the peering request."""

    TRANSIT_GATEWAY_NOT_FOUND = "TRANSIT_GATEWAY_NOT_FOUND"
    TRANSIT_GATEWAY_PEERS_LIMIT_EXCEEDED = "TRANSIT_GATEWAY_PEERS_LIMIT_EXCEEDED"
    MISSING_PERMISSIONS = "MISSING_PERMISSIONS"
    INTERNAL_ERROR = "INTERNAL_ERROR"
    EDGE_LOCATION_PEER_DUPLICATE = "EDGE_LOCATION_PEER_DUPLICATE"
    INVALID_TRANSIT_GATEWAY_STATE = "INVALID_TRANSIT_GATEWAY_STATE"
    TRANSIT_GATEWAY_ENCRYPTION_NOT_SUPPORTED = "TRANSIT_GATEWAY_ENCRYPTION_NOT_SUPPORTED"
    CREATION_FAILED = "CREATION_FAILED"
    DELETION_FAILED = "DELETION_FAILED"

    __str__ = str.__str__


CodePeeringErrorOrStr: TypeAlias = Annotated[CodePeeringError | str, open_enum_validator(CodePeeringError)]
