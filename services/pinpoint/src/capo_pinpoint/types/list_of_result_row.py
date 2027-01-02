"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfResultRow``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.result_row

ListOfResultRow: TypeAlias = list["capo_pinpoint.types.result_row.ResultRow"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfResultRow:
    import capo_pinpoint.types.result_row

    out: ListOfResultRow = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint.types.result_row._deserialize_json(item))
    return out
