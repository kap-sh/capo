"""Generated from Smithy shape ``com.amazonaws.workmail#ActionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.access_control_rule_action

ActionsList: TypeAlias = list[
    "capo_workmail.types.access_control_rule_action.AccessControlRuleAction"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ActionsList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ActionsList:
    return [item for item in data if item is not None]
