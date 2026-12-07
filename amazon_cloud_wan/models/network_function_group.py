from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkFunctionGroup(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the network function group."""


class NetworkFunctionGroupDict(TypedDict):
    name: NotRequired[str]
