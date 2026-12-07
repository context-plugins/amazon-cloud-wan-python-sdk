from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OrganizationsServiceAccessRequest(SdkBaseModel):
    action: str = Field(alias="Action")
    """The action to take for the update request. This can be either ENABLE or DISABLE."""


class OrganizationsServiceAccessRequestDict(TypedDict):
    action: str
