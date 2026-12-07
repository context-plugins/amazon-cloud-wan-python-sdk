from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceNotFoundExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    resource_id: str = Field(alias="ResourceId")
    """The ID of the resource."""

    resource_type: str = Field(alias="ResourceType")
    """The resource type."""

    context: Optional[dict[str, str]] = Field(default=UNSET, alias="Context")
    """The specified resource could not be found."""


class ResourceNotFoundExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
    context: NotRequired[dict[str, str]]
