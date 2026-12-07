from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RoutingPolicyAssociationDetail(SdkBaseModel):
    routing_policy_names: Optional[list[str]] = Field(default=UNSET, alias="RoutingPolicyNames")
    """The names of the routing policies in the association."""

    shared_segments: Optional[list[str]] = Field(default=UNSET, alias="SharedSegments")
    """The names of the segments that are shared with each other in the association."""


class RoutingPolicyAssociationDetailDict(TypedDict):
    routing_policy_names: NotRequired[list[str]]
    shared_segments: NotRequired[list[str]]
