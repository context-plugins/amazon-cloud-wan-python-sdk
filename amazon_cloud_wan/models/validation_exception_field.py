from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ValidationExceptionField(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the field."""

    message: str = Field(alias="Message")
    """The message for the field."""


class ValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
