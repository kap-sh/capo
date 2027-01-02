"""Generated from Smithy shape ``com.amazonaws.connect#RuleAttributeOrConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.rule_attribute_and_condition

RuleAttributeOrConditionList: TypeAlias = list[
    "capo_connect.types.rule_attribute_and_condition.RuleAttributeAndCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RuleAttributeOrConditionList) -> list:
    import capo_connect.types.rule_attribute_and_condition

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.rule_attribute_and_condition._serialize_json(item)
        )
    return out
