"""Generated from Smithy shape ``com.amazonaws.pinpoint#MapOfMessageResult``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.message_result

MapOfMessageResult: TypeAlias = dict[
    "capo_pinpoint.types.__string.__string",
    "capo_pinpoint.types.message_result.MessageResult",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MapOfMessageResult:
    out: MapOfMessageResult = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_pinpoint.types.message_result

        out[key] = capo_pinpoint.types.message_result._deserialize_json(value)
    return out
