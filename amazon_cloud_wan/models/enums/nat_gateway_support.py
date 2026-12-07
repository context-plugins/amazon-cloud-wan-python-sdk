from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NatGatewaySupport(str, Enum):
    """The state of NAT gateway support on the attachment. This is returned only to the core network owner for
    attachment types that support NAT."""

    ENABLED = "ENABLED"
    ENABLING = "ENABLING"
    DISABLED = "DISABLED"
    DISABLING = "DISABLING"
    PENDING_ATTACHMENT_ACCEPTANCE = "PENDING_ATTACHMENT_ACCEPTANCE"

    __str__ = str.__str__


NatGatewaySupportOrStr: TypeAlias = Annotated[NatGatewaySupport | str, open_enum_validator(NatGatewaySupport)]
