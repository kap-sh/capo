"""Generated from Smithy shape ``com.amazonaws.connect#ContactEvaluationAttributeOrConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_evaluation_attribute_and_condition

ContactEvaluationAttributeOrConditionList: TypeAlias = list[
    "capo_connect.types.contact_evaluation_attribute_and_condition.ContactEvaluationAttributeAndCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContactEvaluationAttributeOrConditionList) -> list:
    import capo_connect.types.contact_evaluation_attribute_and_condition

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.contact_evaluation_attribute_and_condition._serialize_json(
                item
            )
        )
    return out
