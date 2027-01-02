"""Generated from Smithy shape ``com.amazonaws.connect#TaskTemplateAttributeOrConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.task_template_attribute_and_condition

TaskTemplateAttributeOrConditionList: TypeAlias = list[
    "capo_connect.types.task_template_attribute_and_condition.TaskTemplateAttributeAndCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TaskTemplateAttributeOrConditionList) -> list:
    import capo_connect.types.task_template_attribute_and_condition

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.task_template_attribute_and_condition._serialize_json(
                item
            )
        )
    return out
