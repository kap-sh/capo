"""Generated from Smithy shape ``com.amazonaws.connect#SingleSelectOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.task_template_single_select_option

SingleSelectOptions: TypeAlias = list[
    "capo_connect.types.task_template_single_select_option.TaskTemplateSingleSelectOption"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SingleSelectOptions) -> list:
    return list(value)


def _deserialize_json(data: list) -> SingleSelectOptions:
    return [item for item in data if item is not None]
