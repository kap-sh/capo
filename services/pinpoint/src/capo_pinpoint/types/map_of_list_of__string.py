"""Generated from Smithy shape ``com.amazonaws.pinpoint#MapOfListOf__string``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.list_of__string

MapOfListOf__string: TypeAlias = dict[
    "capo_pinpoint.types.__string.__string",
    "capo_pinpoint.types.list_of__string.ListOf__string",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: MapOfListOf__string) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_pinpoint.types.list_of__string

        out[key] = capo_pinpoint.types.list_of__string._serialize_json(value)
    return out


def _deserialize_json(data: dict) -> MapOfListOf__string:
    out: MapOfListOf__string = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_pinpoint.types.list_of__string

        out[key] = capo_pinpoint.types.list_of__string._deserialize_json(value)
    return out
