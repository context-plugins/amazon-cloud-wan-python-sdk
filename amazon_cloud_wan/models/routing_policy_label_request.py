from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RoutingPolicyLabelRequest(SdkBaseModel):
    core_network_id: str = Field(alias="CoreNetworkId")
    """The ID of the core network containing the attachment."""

    attachment_id: str = Field(alias="AttachmentId")
    """The ID of the attachment to apply the routing policy label to."""

    routing_policy_label: str = Field(alias="RoutingPolicyLabel")
    """The routing policy label to apply to the attachment."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class RoutingPolicyLabelRequestDict(TypedDict):
    core_network_id: str
    attachment_id: str
    routing_policy_label: str
    client_token: NotRequired[str]
