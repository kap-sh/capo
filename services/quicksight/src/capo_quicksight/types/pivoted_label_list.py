"""Generated from Smithy shape ``com.amazonaws.quicksight#PivotedLabelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.pivoted_label

PivotedLabelList: TypeAlias = list["capo_quicksight.types.pivoted_label.PivotedLabel"]


# --- restJson1 ser/de ---
def _serialize_json(value: PivotedLabelList) -> list:
    import capo_quicksight.types.pivoted_label

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.pivoted_label._serialize_json(item))
    return out


def _deserialize_json(data: list) -> PivotedLabelList:
    import capo_quicksight.types.pivoted_label

    out: PivotedLabelList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.pivoted_label._deserialize_json(item))
    return out
