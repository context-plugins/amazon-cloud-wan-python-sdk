from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NatGatewaySupportAttachmentsNatConfigurationRequest(str, Enum):
    """Specifies whether to enable or disable NAT gateway support on the attachment. When you disable NAT gateway
    support, the attachment keeps its NAT rules but doesn't apply them. To enable NAT gateway support, the attachment
    must have at least one NAT rule, either specified in this request or already configured on the attachment. If you
    omit this parameter, NAT gateway support is unchanged."""

    ENABLE = "ENABLE"
    DISABLE = "DISABLE"

    __str__ = str.__str__


NatGatewaySupportAttachmentsNatConfigurationRequestOrStr: TypeAlias = Annotated[
    NatGatewaySupportAttachmentsNatConfigurationRequest | str,
    open_enum_validator(NatGatewaySupportAttachmentsNatConfigurationRequest),
]
