"""Generated from Smithy shape ``com.amazonaws.pinpoint#MapOfEventsBatch``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.events_batch

MapOfEventsBatch: TypeAlias = dict[
    "capo_pinpoint.types.__string.__string",
    "capo_pinpoint.types.events_batch.EventsBatch",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: MapOfEventsBatch) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_pinpoint.types.events_batch

        out[key] = capo_pinpoint.types.events_batch._serialize_json(value)
    return out
