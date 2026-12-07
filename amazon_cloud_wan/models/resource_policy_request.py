from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourcePolicyRequest(SdkBaseModel):
    policy_document: str = Field(alias="PolicyDocument")
    """The JSON resource policy document."""


class ResourcePolicyRequestDict(TypedDict):
    policy_document: str
