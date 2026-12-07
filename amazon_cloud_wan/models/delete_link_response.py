from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .link import Link, LinkDict


class DeleteLinkResponse(SdkBaseModel):
    link: Optional[Link] = Field(default=UNSET, alias="Link")


class DeleteLinkResponseDict(TypedDict):
    link: NotRequired[LinkDict]
