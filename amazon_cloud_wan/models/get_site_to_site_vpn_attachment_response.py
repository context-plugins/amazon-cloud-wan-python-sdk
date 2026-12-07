from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .site_to_site_vpn_attachment import SiteToSiteVpnAttachment, SiteToSiteVpnAttachmentDict


class GetSiteToSiteVpnAttachmentResponse(SdkBaseModel):
    site_to_site_vpn_attachment: Optional[SiteToSiteVpnAttachment] = Field(
        default=UNSET, alias="SiteToSiteVpnAttachment"
    )


class GetSiteToSiteVpnAttachmentResponseDict(TypedDict):
    site_to_site_vpn_attachment: NotRequired[SiteToSiteVpnAttachmentDict]
