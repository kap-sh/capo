"""Generated from Smithy shape ``com.amazonaws.quicksight#VisualCustomActionOperationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.visual_custom_action_operation

VisualCustomActionOperationList: TypeAlias = list[
    "capo_quicksight.types.visual_custom_action_operation.VisualCustomActionOperation"
]


# --- restJson1 ser/de ---
def _serialize_json(value: VisualCustomActionOperationList) -> list:
    import capo_quicksight.types.visual_custom_action_operation

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.visual_custom_action_operation._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> VisualCustomActionOperationList:
    import capo_quicksight.types.visual_custom_action_operation

    out: VisualCustomActionOperationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.visual_custom_action_operation._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: VisualCustomActionOperationList) -> list[Any]:
    import capo_quicksight.types.visual_custom_action_operation

    return [
        capo_quicksight.types.visual_custom_action_operation._redact_sensitive(item)
        for item in value
    ]
