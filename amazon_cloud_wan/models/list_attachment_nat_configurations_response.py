from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attachment_nat_configuration import AttachmentNatConfiguration, AttachmentNatConfigurationDict


class ListAttachmentNatConfigurationsResponse(SdkBaseModel):
    attachment_nat_configurations: list[AttachmentNatConfiguration] = Field(alias="AttachmentNatConfigurations")
    """The NAT configurations of the attachments."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ListAttachmentNatConfigurationsResponseDict(TypedDict):
    attachment_nat_configurations: list[AttachmentNatConfigurationDict]
    next_token: NotRequired[str]
