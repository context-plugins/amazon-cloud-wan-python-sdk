from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class NetworkResource(SdkBaseModel):
    registered_gateway_arn: Optional[str] = Field(default=UNSET, alias="RegisteredGatewayArn")
    """The ARN of the gateway."""

    core_network_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkId")
    """The ID of a core network."""

    aws_region: Optional[str] = Field(default=UNSET, alias="AwsRegion")
    """The Amazon Web Services Region."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The resource type. The following are the supported resource types for Direct Connect: dxcon dx-gateway dx-vif The
    following are the supported resource types for Network Manager: attachment connect-peer connection core-network
    device link peering site The following are the supported resource types for Amazon VPC: customer-gateway
    transit-gateway transit-gateway-attachment transit-gateway-connect-peer transit-gateway-route-table
    vpn-connection"""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The ARN of the resource."""

    definition: Optional[str] = Field(default=UNSET, alias="Definition")
    """Information about the resource, in JSON format. Network Manager gets this information by describing the resource
    using its Describe API call."""

    definition_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DefinitionTimestamp")
    """The time that the resource definition was retrieved."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags."""

    metadata: Optional[dict[str, str]] = Field(default=UNSET, alias="Metadata")
    """The resource metadata."""


class NetworkResourceDict(TypedDict):
    registered_gateway_arn: NotRequired[str]
    core_network_id: NotRequired[str]
    aws_region: NotRequired[str]
    account_id: NotRequired[str]
    resource_type: NotRequired[str]
    resource_id: NotRequired[str]
    resource_arn: NotRequired[str]
    definition: NotRequired[str]
    definition_timestamp: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
    metadata: NotRequired[dict[str, str]]
