from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttachmentType(str, Enum):
    """The type of attachment."""

    CONNECT = "CONNECT"
    SITE_TO_SITE_VPN = "SITE_TO_SITE_VPN"
    VPC = "VPC"
    DIRECT_CONNECT_GATEWAY = "DIRECT_CONNECT_GATEWAY"
    TRANSIT_GATEWAY_ROUTE_TABLE = "TRANSIT_GATEWAY_ROUTE_TABLE"

    __str__ = str.__str__


AttachmentTypeOrStr: TypeAlias = Annotated[AttachmentType | str, open_enum_validator(AttachmentType)]
