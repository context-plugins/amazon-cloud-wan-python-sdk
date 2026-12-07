from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoreNetworksCoreNetworkPolicyRequest(SdkBaseModel):
    policy_document: str = Field(alias="PolicyDocument")
    """The policy document."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """a core network policy description."""

    latest_version_id: Optional[int] = Field(default=UNSET, alias="LatestVersionId")
    """The ID of a core network policy."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The client token associated with the request."""


class CoreNetworksCoreNetworkPolicyRequestDict(TypedDict):
    policy_document: str
    description: NotRequired[str]
    latest_version_id: NotRequired[int]
    client_token: NotRequired[str]
