"""Generated from Smithy shape ``com.amazonaws.connect#TaskTemplateDefaultFieldValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.task_template_default_field_value

TaskTemplateDefaultFieldValueList: TypeAlias = list[
    "capo_connect.types.task_template_default_field_value.TaskTemplateDefaultFieldValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TaskTemplateDefaultFieldValueList) -> list:
    import capo_connect.types.task_template_default_field_value

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.task_template_default_field_value._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> TaskTemplateDefaultFieldValueList:
    import capo_connect.types.task_template_default_field_value

    out: TaskTemplateDefaultFieldValueList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.task_template_default_field_value._deserialize_json(item)
        )
    return out
