from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .core_network import CoreNetwork, CoreNetworkDict


class GetCoreNetworkResponse(SdkBaseModel):
    core_network: Optional[CoreNetwork] = Field(default=UNSET, alias="CoreNetwork")


class GetCoreNetworkResponseDict(TypedDict):
    core_network: NotRequired[CoreNetworkDict]
