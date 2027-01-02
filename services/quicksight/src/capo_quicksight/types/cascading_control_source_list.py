"""Generated from Smithy shape ``com.amazonaws.quicksight#CascadingControlSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.cascading_control_source

CascadingControlSourceList: TypeAlias = list[
    "capo_quicksight.types.cascading_control_source.CascadingControlSource"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CascadingControlSourceList) -> list:
    import capo_quicksight.types.cascading_control_source

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.cascading_control_source._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CascadingControlSourceList:
    import capo_quicksight.types.cascading_control_source

    out: CascadingControlSourceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.cascading_control_source._deserialize_json(item)
        )
    return out
