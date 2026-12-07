from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization_status import OrganizationStatus, OrganizationStatusDict


class ListOrganizationServiceAccessStatusResponse(SdkBaseModel):
    organization_status: Optional[OrganizationStatus] = Field(default=UNSET, alias="OrganizationStatus")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ListOrganizationServiceAccessStatusResponseDict(TypedDict):
    organization_status: NotRequired[OrganizationStatusDict]
    next_token: NotRequired[str]
