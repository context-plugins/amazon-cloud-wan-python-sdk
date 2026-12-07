from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .core_network_policy_version import CoreNetworkPolicyVersion, CoreNetworkPolicyVersionDict


class ListCoreNetworkPolicyVersionsResponse(SdkBaseModel):
    core_network_policy_versions: Optional[list[CoreNetworkPolicyVersion]] = Field(
        default=UNSET, alias="CoreNetworkPolicyVersions"
    )
    """Describes core network policy versions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ListCoreNetworkPolicyVersionsResponseDict(TypedDict):
    core_network_policy_versions: NotRequired[list[CoreNetworkPolicyVersionDict]]
    next_token: NotRequired[str]
