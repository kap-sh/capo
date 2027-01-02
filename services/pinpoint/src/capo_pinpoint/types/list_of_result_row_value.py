"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfResultRowValue``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.result_row_value

ListOfResultRowValue: TypeAlias = list[
    "capo_pinpoint.types.result_row_value.ResultRowValue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfResultRowValue:
    import capo_pinpoint.types.result_row_value

    out: ListOfResultRowValue = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint.types.result_row_value._deserialize_json(item))
    return out
