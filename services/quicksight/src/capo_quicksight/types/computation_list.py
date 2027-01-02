"""Generated from Smithy shape ``com.amazonaws.quicksight#ComputationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.computation

ComputationList: TypeAlias = list["capo_quicksight.types.computation.Computation"]


# --- restJson1 ser/de ---
def _serialize_json(value: ComputationList) -> list:
    import capo_quicksight.types.computation

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.computation._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ComputationList:
    import capo_quicksight.types.computation

    out: ComputationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.computation._deserialize_json(item))
    return out


def _redact_sensitive(value: ComputationList) -> list[Any]:
    import capo_quicksight.types.computation

    return [capo_quicksight.types.computation._redact_sensitive(item) for item in value]
