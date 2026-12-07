from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .edge_override import EdgeOverride, EdgeOverrideDict
from .network_function_group import NetworkFunctionGroup, NetworkFunctionGroupDict


class Via(SdkBaseModel):
    network_function_groups: Optional[list[NetworkFunctionGroup]] = Field(default=UNSET, alias="NetworkFunctionGroups")
    """The list of network function groups associated with the service insertion action."""

    with_edge_overrides: Optional[list[EdgeOverride]] = Field(default=UNSET, alias="WithEdgeOverrides")
    """Describes any edge overrides. An edge override is a specific edge to be used for traffic."""


class ViaDict(TypedDict):
    network_function_groups: NotRequired[list[NetworkFunctionGroupDict]]
    with_edge_overrides: NotRequired[list[EdgeOverrideDict]]
