"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AccessRuleConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.access_rule_condition

AccessRuleConditionList: TypeAlias = list[
    "capo_amplifygen3.types.access_rule_condition.AccessRuleCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AccessRuleConditionList) -> list:
    import capo_amplifygen3.types.access_rule_condition

    out: list = []
    for item in value:
        out.append(capo_amplifygen3.types.access_rule_condition._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AccessRuleConditionList:
    import capo_amplifygen3.types.access_rule_condition

    out: AccessRuleConditionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.access_rule_condition._deserialize_json(item))
    return out
