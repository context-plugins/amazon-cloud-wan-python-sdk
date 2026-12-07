from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .core_network_policy import CoreNetworkPolicy, CoreNetworkPolicyDict


class RestoreCoreNetworkPolicyVersionResponse(SdkBaseModel):
    core_network_policy: Optional[CoreNetworkPolicy] = Field(default=UNSET, alias="CoreNetworkPolicy")


class RestoreCoreNetworkPolicyVersionResponseDict(TypedDict):
    core_network_policy: NotRequired[CoreNetworkPolicyDict]
