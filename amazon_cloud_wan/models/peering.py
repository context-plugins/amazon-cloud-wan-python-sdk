from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.peering_type import PeeringTypeOrStr
from .enums.state_peering import StatePeeringOrStr
from .peering_error import PeeringError, PeeringErrorDict
from .tag_model import TagModel, TagModelDict


class Peering(SdkBaseModel):
    core_network_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkId")
    """The ID of the core network for the peering request."""

    core_network_arn: Optional[str] = Field(default=UNSET, alias="CoreNetworkArn")
    """The ARN of a core network."""

    peering_id: Optional[str] = Field(default=UNSET, alias="PeeringId")
    """The ID of the peering attachment."""

    owner_account_id: Optional[str] = Field(default=UNSET, alias="OwnerAccountId")
    """The ID of the account owner."""

    peering_type: Optional[PeeringTypeOrStr] = Field(default=UNSET, alias="PeeringType")
    """The type of peering. This will be TRANSIT_GATEWAY."""

    state: Optional[StatePeeringOrStr] = Field(default=UNSET, alias="State")
    """The current state of the peering connection."""

    edge_location: Optional[str] = Field(default=UNSET, alias="EdgeLocation")
    """The edge location for the peer."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The resource ARN of the peer."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The list of key-value tags associated with the peering."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when the attachment peer was created."""

    last_modification_errors: Optional[list[PeeringError]] = Field(default=UNSET, alias="LastModificationErrors")
    """Describes the error associated with the peering request."""


class PeeringDict(TypedDict):
    core_network_id: NotRequired[str]
    core_network_arn: NotRequired[str]
    peering_id: NotRequired[str]
    owner_account_id: NotRequired[str]
    peering_type: NotRequired[PeeringTypeOrStr]
    state: NotRequired[StatePeeringOrStr]
    edge_location: NotRequired[str]
    resource_arn: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    created_at: NotRequired[RFC3339DateTime]
    last_modification_errors: NotRequired[list[PeeringErrorDict]]
