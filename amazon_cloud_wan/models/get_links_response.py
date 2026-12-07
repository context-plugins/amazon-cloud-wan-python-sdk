from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .link import Link, LinkDict


class GetLinksResponse(SdkBaseModel):
    links: Optional[list[Link]] = Field(default=UNSET, alias="Links")
    """The links."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class GetLinksResponseDict(TypedDict):
    links: NotRequired[list[LinkDict]]
    next_token: NotRequired[str]
