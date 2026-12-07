from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .core_network_edge import CoreNetworkEdge, CoreNetworkEdgeDict
from .core_network_network_function_group import CoreNetworkNetworkFunctionGroup, CoreNetworkNetworkFunctionGroupDict
from .core_network_segment import CoreNetworkSegment, CoreNetworkSegmentDict
from .enums.state_aws_network_manager_core_networks_api import StateAwsNetworkManagerCoreNetworksApiOrStr
from .tag_model import TagModel, TagModelDict


class CoreNetwork(SdkBaseModel):
    global_network_id: Optional[str] = Field(default=UNSET, alias="GlobalNetworkId")
    """The ID of the global network that your core network is a part of."""

    core_network_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkId")
    """The ID of a core network."""

    core_network_arn: Optional[str] = Field(default=UNSET, alias="CoreNetworkArn")
    """The ARN of a core network."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of a core network."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when a core network was created."""

    state: Optional[StateAwsNetworkManagerCoreNetworksApiOrStr] = Field(default=UNSET, alias="State")
    """The current state of a core network."""

    segments: Optional[list[CoreNetworkSegment]] = Field(default=UNSET, alias="Segments")
    """The segments within a core network."""

    network_function_groups: Optional[list[CoreNetworkNetworkFunctionGroup]] = Field(
        default=UNSET, alias="NetworkFunctionGroups"
    )
    """The network function groups associated with a core network."""

    edges: Optional[list[CoreNetworkEdge]] = Field(default=UNSET, alias="Edges")
    """The edges within a core network."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The list of key-value tags associated with a core network."""


class CoreNetworkDict(TypedDict):
    global_network_id: NotRequired[str]
    core_network_id: NotRequired[str]
    core_network_arn: NotRequired[str]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    state: NotRequired[StateAwsNetworkManagerCoreNetworksApiOrStr]
    segments: NotRequired[list[CoreNetworkSegmentDict]]
    network_function_groups: NotRequired[list[CoreNetworkNetworkFunctionGroupDict]]
    edges: NotRequired[list[CoreNetworkEdgeDict]]
    tags: NotRequired[list[TagModelDict]]
