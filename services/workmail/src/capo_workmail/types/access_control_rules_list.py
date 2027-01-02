"""Generated from Smithy shape ``com.amazonaws.workmail#AccessControlRulesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.access_control_rule

AccessControlRulesList: TypeAlias = list[
    "capo_workmail.types.access_control_rule.AccessControlRule"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AccessControlRulesList:
    import capo_workmail.types.access_control_rule

    out: AccessControlRulesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workmail.types.access_control_rule._deserialize_aws_json_1_1(item)
        )
    return out
