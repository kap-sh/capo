"""Generated from Smithy shape ``com.amazonaws.notifications#ManagedRuleArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.managed_rule_arn

ManagedRuleArns: TypeAlias = list[
    "capo_notifications.types.managed_rule_arn.ManagedRuleArn"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ManagedRuleArns:
    return [item for item in data if item is not None]
