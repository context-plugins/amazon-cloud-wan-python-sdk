from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization_status import OrganizationStatus, OrganizationStatusDict


class StartOrganizationServiceAccessUpdateResponse(SdkBaseModel):
    organization_status: Optional[OrganizationStatus] = Field(default=UNSET, alias="OrganizationStatus")


class StartOrganizationServiceAccessUpdateResponseDict(TypedDict):
    organization_status: NotRequired[OrganizationStatusDict]
