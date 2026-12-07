from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagsRequest(SdkBaseModel):
    tags: list[TagModel] = Field(alias="Tags")
    """The tags to apply to the specified resource."""


class TagsRequestDict(TypedDict):
    tags: list[TagModelDict]
