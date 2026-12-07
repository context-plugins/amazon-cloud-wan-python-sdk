from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountStatus(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The ID of an account within the Amazon Web Services Organization."""

    slr_deployment_status: Optional[str] = Field(default=UNSET, alias="SLRDeploymentStatus")
    """The status of SLR deployment for the account."""


class AccountStatusDict(TypedDict):
    account_id: NotRequired[str]
    slr_deployment_status: NotRequired[str]
