from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .core_network_change import CoreNetworkChange, CoreNetworkChangeDict


class GetCoreNetworkChangeSetResponse(SdkBaseModel):
    core_network_changes: Optional[list[CoreNetworkChange]] = Field(default=UNSET, alias="CoreNetworkChanges")
    """Describes a core network changes."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class GetCoreNetworkChangeSetResponseDict(TypedDict):
    core_network_changes: NotRequired[list[CoreNetworkChangeDict]]
    next_token: NotRequired[str]
