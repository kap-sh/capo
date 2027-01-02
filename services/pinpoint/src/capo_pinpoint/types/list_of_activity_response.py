"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfActivityResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.activity_response

ListOfActivityResponse: TypeAlias = list[
    "capo_pinpoint.types.activity_response.ActivityResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfActivityResponse:
    import capo_pinpoint.types.activity_response

    out: ListOfActivityResponse = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint.types.activity_response._deserialize_json(item))
    return out
