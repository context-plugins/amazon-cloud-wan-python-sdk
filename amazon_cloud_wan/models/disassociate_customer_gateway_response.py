from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customer_gateway_association import CustomerGatewayAssociation, CustomerGatewayAssociationDict


class DisassociateCustomerGatewayResponse(SdkBaseModel):
    customer_gateway_association: Optional[CustomerGatewayAssociation] = Field(
        default=UNSET, alias="CustomerGatewayAssociation"
    )


class DisassociateCustomerGatewayResponseDict(TypedDict):
    customer_gateway_association: NotRequired[CustomerGatewayAssociationDict]
