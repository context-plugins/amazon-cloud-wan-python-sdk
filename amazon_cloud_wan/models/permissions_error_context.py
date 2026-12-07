from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PermissionsErrorContext(SdkBaseModel):
    missing_permission: Optional[str] = Field(default=UNSET, alias="MissingPermission")
    """The missing permissions."""


class PermissionsErrorContextDict(TypedDict):
    missing_permission: NotRequired[str]
