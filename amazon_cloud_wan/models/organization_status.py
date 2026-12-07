from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_status import AccountStatus, AccountStatusDict


class OrganizationStatus(SdkBaseModel):
    organization_id: Optional[str] = Field(default=UNSET, alias="OrganizationId")
    """The ID of an Amazon Web Services Organization."""

    organization_aws_service_access_status: Optional[str] = Field(
        default=UNSET, alias="OrganizationAwsServiceAccessStatus"
    )
    """The status of the organization's AWS service access. This will be ENABLED or DISABLED."""

    slr_deployment_status: Optional[str] = Field(default=UNSET, alias="SLRDeploymentStatus")
    """The status of the SLR deployment for the account. This will be either SUCCEEDED or IN_PROGRESS."""

    account_status_list: Optional[list[AccountStatus]] = Field(default=UNSET, alias="AccountStatusList")
    """The current service-linked role (SLR) deployment status for an Amazon Web Services Organization's accounts. This
    will be either SUCCEEDED or IN_PROGRESS."""


class OrganizationStatusDict(TypedDict):
    organization_id: NotRequired[str]
    organization_aws_service_access_status: NotRequired[str]
    slr_deployment_status: NotRequired[str]
    account_status_list: NotRequired[list[AccountStatusDict]]
