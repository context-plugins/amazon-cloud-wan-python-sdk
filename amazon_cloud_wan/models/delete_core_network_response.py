from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .core_network import CoreNetwork, CoreNetworkDict


class DeleteCoreNetworkResponse(SdkBaseModel):
    core_network: Optional[CoreNetwork] = Field(default=UNSET, alias="CoreNetwork")


class DeleteCoreNetworkResponseDict(TypedDict):
    core_network: NotRequired[CoreNetworkDict]
