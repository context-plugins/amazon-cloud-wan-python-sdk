from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protocol_aws_network_manager_operations_api import ProtocolAwsNetworkManagerOperationsApiOrStr


class ConnectAttachmentOptions(SdkBaseModel):
    protocol: Optional[ProtocolAwsNetworkManagerOperationsApiOrStr] = Field(default=UNSET, alias="Protocol")
    """The protocol used for the attachment connection."""


class ConnectAttachmentOptionsDict(TypedDict):
    protocol: NotRequired[ProtocolAwsNetworkManagerOperationsApiOrStr]
