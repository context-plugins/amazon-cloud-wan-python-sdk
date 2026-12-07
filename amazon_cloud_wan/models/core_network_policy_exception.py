from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .core_network_policy_error import CoreNetworkPolicyError, CoreNetworkPolicyErrorDict


class CoreNetworkPolicyException(SdkBaseModel):
    message: str = Field(alias="Message")
    errors: Optional[list[CoreNetworkPolicyError]] = Field(default=UNSET, alias="Errors")
    """Describes a core network policy exception."""


class CoreNetworkPolicyExceptionDict(TypedDict):
    message: str
    errors: NotRequired[list[CoreNetworkPolicyErrorDict]]
