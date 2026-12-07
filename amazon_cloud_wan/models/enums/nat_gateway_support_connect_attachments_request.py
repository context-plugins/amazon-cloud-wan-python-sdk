from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NatGatewaySupportConnectAttachmentsRequest(str, Enum):
    """Specifies whether to enable NAT gateway support on the Connect attachment. NAT is supported only on Connect
    attachments that use the GRE tunnel protocol. Tunnel-less Connect attachments aren't supported. To enable NAT
    gateway support, you must also specify at least one NAT rule. If you don't specify a value, NAT gateway support is
    disabled. Only the core network owner can configure NAT on an attachment."""

    ENABLE = "ENABLE"
    DISABLE = "DISABLE"

    __str__ = str.__str__


NatGatewaySupportConnectAttachmentsRequestOrStr: TypeAlias = Annotated[
    NatGatewaySupportConnectAttachmentsRequest | str, open_enum_validator(NatGatewaySupportConnectAttachmentsRequest)
]
