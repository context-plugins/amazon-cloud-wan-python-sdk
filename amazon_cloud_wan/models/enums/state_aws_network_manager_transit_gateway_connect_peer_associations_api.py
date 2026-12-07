from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAwsNetworkManagerTransitGatewayConnectPeerAssociationsApi(str, Enum):
    """The state of the association."""

    PENDING = "PENDING"
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"
    DELETED = "DELETED"

    __str__ = str.__str__


StateAwsNetworkManagerTransitGatewayConnectPeerAssociationsApiOrStr: TypeAlias = Annotated[
    StateAwsNetworkManagerTransitGatewayConnectPeerAssociationsApi | str,
    open_enum_validator(StateAwsNetworkManagerTransitGatewayConnectPeerAssociationsApi),
]
