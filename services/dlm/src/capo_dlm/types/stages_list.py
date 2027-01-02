"""Generated from Smithy shape ``com.amazonaws.dlm#StagesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dlm.types.stage_values

StagesList: TypeAlias = list["capo_dlm.types.stage_values.StageValues"]


# --- restJson1 ser/de ---
def _serialize_json(value: StagesList) -> list:
    import capo_dlm.types.stage_values

    out: list = []
    for item in value:
        out.append(capo_dlm.types.stage_values._serialize_json(item))
    return out


def _deserialize_json(data: list) -> StagesList:
    import capo_dlm.types.stage_values

    out: StagesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dlm.types.stage_values._deserialize_json(item))
    return out
