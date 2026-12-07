from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customer_gateway_association import CustomerGatewayAssociation, CustomerGatewayAssociationDict


class GetCustomerGatewayAssociationsResponse(SdkBaseModel):
    customer_gateway_associations: Optional[list[CustomerGatewayAssociation]] = Field(
        default=UNSET, alias="CustomerGatewayAssociations"
    )
    """The customer gateway associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class GetCustomerGatewayAssociationsResponseDict(TypedDict):
    customer_gateway_associations: NotRequired[list[CustomerGatewayAssociationDict]]
    next_token: NotRequired[str]
