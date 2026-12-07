from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .global_network import GlobalNetwork, GlobalNetworkDict


class DeleteGlobalNetworkResponse(SdkBaseModel):
    global_network: Optional[GlobalNetwork] = Field(default=UNSET, alias="GlobalNetwork")


class DeleteGlobalNetworkResponseDict(TypedDict):
    global_network: NotRequired[GlobalNetworkDict]
