from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_aws_network_manager_sites_api import StateAwsNetworkManagerSitesApiOrStr
from .location import Location, LocationDict
from .tag_model import TagModel, TagModelDict


class Site(SdkBaseModel):
    site_id: Optional[str] = Field(default=UNSET, alias="SiteId")
    """The ID of the site."""

    site_arn: Optional[str] = Field(default=UNSET, alias="SiteArn")
    """The Amazon Resource Name (ARN) of the site."""

    global_network_id: Optional[str] = Field(default=UNSET, alias="GlobalNetworkId")
    """The ID of the global network."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the site."""

    location: Optional[Location] = Field(default=UNSET, alias="Location")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time that the site was created."""

    state: Optional[StateAwsNetworkManagerSitesApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the site."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the site."""


class SiteDict(TypedDict):
    site_id: NotRequired[str]
    site_arn: NotRequired[str]
    global_network_id: NotRequired[str]
    description: NotRequired[str]
    location: NotRequired[LocationDict]
    created_at: NotRequired[RFC3339DateTime]
    state: NotRequired[StateAwsNetworkManagerSitesApiOrStr]
    tags: NotRequired[list[TagModelDict]]
