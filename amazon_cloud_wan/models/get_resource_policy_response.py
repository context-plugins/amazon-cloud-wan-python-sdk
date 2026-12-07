from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetResourcePolicyResponse(SdkBaseModel):
    policy_document: Optional[str] = Field(default=UNSET, alias="PolicyDocument")
    """The resource policy document."""


class GetResourcePolicyResponseDict(TypedDict):
    policy_document: NotRequired[str]
