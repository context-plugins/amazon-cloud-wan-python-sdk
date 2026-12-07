from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attachment import Attachment, AttachmentDict


class SiteToSiteVpnAttachment(SdkBaseModel):
    attachment: Optional[Attachment] = Field(default=UNSET, alias="Attachment")
    vpn_connection_arn: Optional[str] = Field(default=UNSET, alias="VpnConnectionArn")
    """The ARN of the site-to-site VPN attachment."""


class SiteToSiteVpnAttachmentDict(TypedDict):
    attachment: NotRequired[AttachmentDict]
    vpn_connection_arn: NotRequired[str]
