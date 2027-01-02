"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfApplicationResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.application_response

ListOfApplicationResponse: TypeAlias = list[
    "capo_pinpoint.types.application_response.ApplicationResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfApplicationResponse:
    import capo_pinpoint.types.application_response

    out: ListOfApplicationResponse = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint.types.application_response._deserialize_json(item))
    return out
