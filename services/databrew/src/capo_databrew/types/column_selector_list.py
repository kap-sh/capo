"""Generated from Smithy shape ``com.amazonaws.databrew#ColumnSelectorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_databrew.types.column_selector

ColumnSelectorList: TypeAlias = list[
    "capo_databrew.types.column_selector.ColumnSelector"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnSelectorList) -> list:
    import capo_databrew.types.column_selector

    out: list = []
    for item in value:
        out.append(capo_databrew.types.column_selector._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ColumnSelectorList:
    import capo_databrew.types.column_selector

    out: ColumnSelectorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_databrew.types.column_selector._deserialize_json(item))
    return out
