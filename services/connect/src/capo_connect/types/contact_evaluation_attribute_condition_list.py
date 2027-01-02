"""Generated from Smithy shape ``com.amazonaws.connect#ContactEvaluationAttributeConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_evaluation_attribute_condition

ContactEvaluationAttributeConditionList: TypeAlias = list[
    "capo_connect.types.contact_evaluation_attribute_condition.ContactEvaluationAttributeCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContactEvaluationAttributeConditionList) -> list:
    import capo_connect.types.contact_evaluation_attribute_condition

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.contact_evaluation_attribute_condition._serialize_json(
                item
            )
        )
    return out
