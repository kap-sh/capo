"""Generated from Smithy shape ``com.amazonaws.quicksight#ContributorDimensionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.column_identifier

ContributorDimensionList: TypeAlias = list[
    "capo_quicksight.types.column_identifier.ColumnIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContributorDimensionList) -> list:
    import capo_quicksight.types.column_identifier

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.column_identifier._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ContributorDimensionList:
    import capo_quicksight.types.column_identifier

    out: ContributorDimensionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.column_identifier._deserialize_json(item))
    return out
