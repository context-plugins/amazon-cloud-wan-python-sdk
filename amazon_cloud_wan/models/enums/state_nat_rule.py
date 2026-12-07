from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateNatRule(str, Enum):
    """The state of the NAT rule. The possible values are the following: CREATING: The rule is being created. MODIFYING:
    The rule is being modified. DELETING: The rule is being deleted. ACTIVATING: NAT gateway support is being enabled,
    and the rule is being applied. ACTIVATED: NAT gateway support is enabled, and the rule is applied. DEACTIVATING: NAT
    gateway support is being disabled, and the rule is being removed from use. DEACTIVATED: NAT gateway support is
    disabled, and the rule isn't applied. FAILED: The attachment failed to be created, and the rule isn't applied.
    PENDING_ATTACHMENT_ACCEPTANCE: T"""

    CREATING = "CREATING"
    MODIFYING = "MODIFYING"
    DELETING = "DELETING"
    ACTIVATED = "ACTIVATED"
    ACTIVATING = "ACTIVATING"
    DEACTIVATED = "DEACTIVATED"
    DEACTIVATING = "DEACTIVATING"
    FAILED = "FAILED"
    PENDING_ATTACHMENT_ACCEPTANCE = "PENDING_ATTACHMENT_ACCEPTANCE"

    __str__ = str.__str__


StateNatRuleOrStr: TypeAlias = Annotated[StateNatRule | str, open_enum_validator(StateNatRule)]
