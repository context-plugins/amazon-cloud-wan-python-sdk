from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_aws_network_manager_global_networks_api import StateAwsNetworkManagerGlobalNetworksApiOrStr
from .tag_model import TagModel, TagModelDict


class GlobalNetwork(SdkBaseModel):
    global_network_id: Optional[str] = Field(default=UNSET, alias="GlobalNetworkId")
    """The ID of the global network."""

    global_network_arn: Optional[str] = Field(default=UNSET, alias="GlobalNetworkArn")
    """The Amazon Resource Name (ARN) of the global network."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the global network."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time that the global network was created."""

    state: Optional[StateAwsNetworkManagerGlobalNetworksApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the global network."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the global network."""


class GlobalNetworkDict(TypedDict):
    global_network_id: NotRequired[str]
    global_network_arn: NotRequired[str]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    state: NotRequired[StateAwsNetworkManagerGlobalNetworksApiOrStr]
    tags: NotRequired[list[TagModelDict]]
