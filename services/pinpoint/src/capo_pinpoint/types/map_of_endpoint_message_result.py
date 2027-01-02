"""Generated from Smithy shape ``com.amazonaws.pinpoint#MapOfEndpointMessageResult``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.endpoint_message_result

MapOfEndpointMessageResult: TypeAlias = dict[
    "capo_pinpoint.types.__string.__string",
    "capo_pinpoint.types.endpoint_message_result.EndpointMessageResult",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MapOfEndpointMessageResult:
    out: MapOfEndpointMessageResult = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_pinpoint.types.endpoint_message_result

        out[key] = capo_pinpoint.types.endpoint_message_result._deserialize_json(value)
    return out
