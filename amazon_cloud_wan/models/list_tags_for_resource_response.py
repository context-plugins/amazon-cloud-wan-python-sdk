from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ListTagsForResourceResponse(SdkBaseModel):
    tag_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagList")
    """The list of tags."""


class ListTagsForResourceResponseDict(TypedDict):
    tag_list: NotRequired[list[TagModelDict]]
