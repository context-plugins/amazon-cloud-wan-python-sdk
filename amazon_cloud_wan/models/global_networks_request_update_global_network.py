from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlobalNetworksRequestUpdateGlobalNetwork(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the global network. Constraints: Maximum length of 256 characters."""


class GlobalNetworksRequestUpdateGlobalNetworkDict(TypedDict):
    description: NotRequired[str]
