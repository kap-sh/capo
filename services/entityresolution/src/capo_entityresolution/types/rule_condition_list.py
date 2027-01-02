"""Generated from Smithy shape ``com.amazonaws.entityresolution#RuleConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.rule_condition

RuleConditionList: TypeAlias = list[
    "capo_entityresolution.types.rule_condition.RuleCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RuleConditionList) -> list:
    import capo_entityresolution.types.rule_condition

    out: list = []
    for item in value:
        out.append(capo_entityresolution.types.rule_condition._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RuleConditionList:
    import capo_entityresolution.types.rule_condition

    out: RuleConditionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_entityresolution.types.rule_condition._deserialize_json(item))
    return out
