from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection import Connection, ConnectionDict


class GetConnectionsResponse(SdkBaseModel):
    connections: Optional[list[Connection]] = Field(default=UNSET, alias="Connections")
    """Information about the connections."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use for the next page of results."""


class GetConnectionsResponseDict(TypedDict):
    connections: NotRequired[list[ConnectionDict]]
    next_token: NotRequired[str]
