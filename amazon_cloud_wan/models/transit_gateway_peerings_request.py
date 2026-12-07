from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TransitGatewayPeeringsRequest(SdkBaseModel):
    core_network_id: str = Field(alias="CoreNetworkId")
    """The ID of a core network."""

    transit_gateway_arn: str = Field(alias="TransitGatewayArn")
    """The ARN of the transit gateway for the peering request."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The list of key-value tags associated with the request."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The client token associated with the request."""


class TransitGatewayPeeringsRequestDict(TypedDict):
    core_network_id: str
    transit_gateway_arn: str
    tags: NotRequired[list[TagModelDict]]
    client_token: NotRequired[str]
