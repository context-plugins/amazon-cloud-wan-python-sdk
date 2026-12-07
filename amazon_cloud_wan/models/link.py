from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .bandwidth import Bandwidth, BandwidthDict
from .enums.state_aws_network_manager_links_api import StateAwsNetworkManagerLinksApiOrStr
from .tag_model import TagModel, TagModelDict


class Link(SdkBaseModel):
    link_id: Optional[str] = Field(default=UNSET, alias="LinkId")
    """The ID of the link."""

    link_arn: Optional[str] = Field(default=UNSET, alias="LinkArn")
    """The Amazon Resource Name (ARN) of the link."""

    global_network_id: Optional[str] = Field(default=UNSET, alias="GlobalNetworkId")
    """The ID of the global network."""

    site_id: Optional[str] = Field(default=UNSET, alias="SiteId")
    """The ID of the site."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the link."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type of the link."""

    bandwidth: Optional[Bandwidth] = Field(default=UNSET, alias="Bandwidth")
    provider: Optional[str] = Field(default=UNSET, alias="Provider")
    """The provider of the link."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time that the link was created."""

    state: Optional[StateAwsNetworkManagerLinksApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the link."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the link."""


class LinkDict(TypedDict):
    link_id: NotRequired[str]
    link_arn: NotRequired[str]
    global_network_id: NotRequired[str]
    site_id: NotRequired[str]
    description: NotRequired[str]
    type_: NotRequired[str]
    bandwidth: NotRequired[BandwidthDict]
    provider: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    state: NotRequired[StateAwsNetworkManagerLinksApiOrStr]
    tags: NotRequired[list[TagModelDict]]
