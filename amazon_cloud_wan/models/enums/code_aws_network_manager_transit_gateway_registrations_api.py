from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeAwsNetworkManagerTransitGatewayRegistrationsApi(str, Enum):
    """The code for the state reason."""

    PENDING = "PENDING"
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"
    DELETED = "DELETED"
    FAILED = "FAILED"

    __str__ = str.__str__


CodeAwsNetworkManagerTransitGatewayRegistrationsApiOrStr: TypeAlias = Annotated[
    CodeAwsNetworkManagerTransitGatewayRegistrationsApi | str,
    open_enum_validator(CodeAwsNetworkManagerTransitGatewayRegistrationsApi),
]
