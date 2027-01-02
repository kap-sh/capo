"""Generated from Smithy shape ``com.amazonaws.pinpoint#MapOfEventItemResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.event_item_response

MapOfEventItemResponse: TypeAlias = dict[
    "capo_pinpoint.types.__string.__string",
    "capo_pinpoint.types.event_item_response.EventItemResponse",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MapOfEventItemResponse:
    out: MapOfEventItemResponse = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_pinpoint.types.event_item_response

        out[key] = capo_pinpoint.types.event_item_response._deserialize_json(value)
    return out
