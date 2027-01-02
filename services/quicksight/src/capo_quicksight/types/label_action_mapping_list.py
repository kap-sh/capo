"""Generated from Smithy shape ``com.amazonaws.quicksight#LabelActionMappingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.label_action_mapping

LabelActionMappingList: TypeAlias = list[
    "capo_quicksight.types.label_action_mapping.LabelActionMapping"
]


# --- restJson1 ser/de ---
def _serialize_json(value: LabelActionMappingList) -> list:
    import capo_quicksight.types.label_action_mapping

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.label_action_mapping._serialize_json(item))
    return out


def _deserialize_json(data: list) -> LabelActionMappingList:
    import capo_quicksight.types.label_action_mapping

    out: LabelActionMappingList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.label_action_mapping._deserialize_json(item))
    return out
