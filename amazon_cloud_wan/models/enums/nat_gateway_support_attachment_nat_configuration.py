from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NatGatewaySupportAttachmentNatConfiguration(str, Enum):
    """The state of NAT gateway support on the attachment."""

    ENABLED = "ENABLED"
    ENABLING = "ENABLING"
    DISABLED = "DISABLED"
    DISABLING = "DISABLING"
    PENDING_ATTACHMENT_ACCEPTANCE = "PENDING_ATTACHMENT_ACCEPTANCE"

    __str__ = str.__str__


NatGatewaySupportAttachmentNatConfigurationOrStr: TypeAlias = Annotated[
    NatGatewaySupportAttachmentNatConfiguration | str, open_enum_validator(NatGatewaySupportAttachmentNatConfiguration)
]
