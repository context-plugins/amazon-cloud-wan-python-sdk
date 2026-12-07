from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkResourceCount(SdkBaseModel):
    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The resource type."""

    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The resource count."""


class NetworkResourceCountDict(TypedDict):
    resource_type: NotRequired[str]
    count: NotRequired[int]
