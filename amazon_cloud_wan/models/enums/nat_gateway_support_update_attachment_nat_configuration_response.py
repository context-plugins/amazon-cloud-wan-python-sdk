from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NatGatewaySupportUpdateAttachmentNatConfigurationResponse(str, Enum):
    """The state of NAT gateway support on the attachment. The transitional states ENABLING and DISABLING change to
    ENABLED or DISABLED after the update is applied. The state is PENDING_ATTACHMENT_ACCEPTANCE when NAT gateway support
    is enabled on an attachment that is pending acceptance."""

    ENABLED = "ENABLED"
    ENABLING = "ENABLING"
    DISABLED = "DISABLED"
    DISABLING = "DISABLING"
    PENDING_ATTACHMENT_ACCEPTANCE = "PENDING_ATTACHMENT_ACCEPTANCE"

    __str__ = str.__str__


NatGatewaySupportUpdateAttachmentNatConfigurationResponseOrStr: TypeAlias = Annotated[
    NatGatewaySupportUpdateAttachmentNatConfigurationResponse | str,
    open_enum_validator(NatGatewaySupportUpdateAttachmentNatConfigurationResponse),
]
