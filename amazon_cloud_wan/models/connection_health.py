from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr
from .enums.type import TypeOrStr


class ConnectionHealth(SdkBaseModel):
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """The connection type."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """The connection status."""

    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """The time the status was last updated."""


class ConnectionHealthDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    status: NotRequired[StatusOrStr]
    timestamp: NotRequired[RFC3339DateTime]
