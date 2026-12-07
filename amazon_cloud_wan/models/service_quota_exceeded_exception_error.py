from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    """The error message."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The resource type."""

    limit_code: str = Field(alias="LimitCode")
    """The limit code."""

    service_code: str = Field(alias="ServiceCode")
    """The service code."""


class ServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
    limit_code: str
    service_code: str
