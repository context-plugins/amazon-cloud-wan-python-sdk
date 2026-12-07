from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAwsNetworkManagerCustomerGatewayAssociationsApi(str, Enum):
    """The association state."""

    PENDING = "PENDING"
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"
    DELETED = "DELETED"

    __str__ = str.__str__


StateAwsNetworkManagerCustomerGatewayAssociationsApiOrStr: TypeAlias = Annotated[
    StateAwsNetworkManagerCustomerGatewayAssociationsApi | str,
    open_enum_validator(StateAwsNetworkManagerCustomerGatewayAssociationsApi),
]
