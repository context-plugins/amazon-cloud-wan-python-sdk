from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Relationship(SdkBaseModel):
    from_: Optional[str] = Field(default=UNSET, alias="From")
    """The ARN of the resource."""

    to: Optional[str] = Field(default=UNSET, alias="To")
    """The ARN of the resource."""


class RelationshipDict(TypedDict):
    from_: NotRequired[str]
    to: NotRequired[str]
