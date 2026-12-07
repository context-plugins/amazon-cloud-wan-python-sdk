from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason import ReasonOrStr
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class ValidationExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    reason: Optional[ReasonOrStr] = Field(default=UNSET, alias="Reason")
    """The reason for the error."""

    fields: Optional[list[ValidationExceptionField]] = Field(default=UNSET, alias="Fields")
    """The fields that caused the error, if applicable."""


class ValidationExceptionErrorDict(TypedDict):
    message: str
    reason: NotRequired[ReasonOrStr]
    fields: NotRequired[list[ValidationExceptionFieldDict]]
