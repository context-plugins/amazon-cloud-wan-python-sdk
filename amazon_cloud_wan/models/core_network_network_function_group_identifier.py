from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoreNetworkNetworkFunctionGroupIdentifier(SdkBaseModel):
    core_network_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkId")
    """The ID of the core network."""

    network_function_group_name: Optional[str] = Field(default=UNSET, alias="NetworkFunctionGroupName")
    """The network function group name."""

    edge_location: Optional[str] = Field(default=UNSET, alias="EdgeLocation")
    """The location for the core network edge."""


class CoreNetworkNetworkFunctionGroupIdentifierDict(TypedDict):
    core_network_id: NotRequired[str]
    network_function_group_name: NotRequired[str]
    edge_location: NotRequired[str]
