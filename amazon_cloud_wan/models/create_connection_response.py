from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection import Connection, ConnectionDict


class CreateConnectionResponse(SdkBaseModel):
    connection: Optional[Connection] = Field(default=UNSET, alias="Connection")


class CreateConnectionResponseDict(TypedDict):
    connection: NotRequired[ConnectionDict]
