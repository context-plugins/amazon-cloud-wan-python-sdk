from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachment(SdkBaseModel):
    edge_locations: Optional[list[str]] = Field(default=UNSET, alias="EdgeLocations")
    """One or more edge locations to update for the Direct Connect gateway attachment. The updated array of edge
    locations overwrites the previous array of locations. EdgeLocations is only used for Direct Connect gateway
    attachments."""


class DirectConnectGatewayAttachmentsRequestUpdateDirectConnectGatewayAttachmentDict(TypedDict):
    edge_locations: NotRequired[list[str]]
