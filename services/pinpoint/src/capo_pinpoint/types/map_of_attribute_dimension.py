"""Generated from Smithy shape ``com.amazonaws.pinpoint#MapOfAttributeDimension``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.attribute_dimension

MapOfAttributeDimension: TypeAlias = dict[
    "capo_pinpoint.types.__string.__string",
    "capo_pinpoint.types.attribute_dimension.AttributeDimension",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: MapOfAttributeDimension) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_pinpoint.types.attribute_dimension

        out[key] = capo_pinpoint.types.attribute_dimension._serialize_json(value)
    return out


def _deserialize_json(data: dict) -> MapOfAttributeDimension:
    out: MapOfAttributeDimension = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_pinpoint.types.attribute_dimension

        out[key] = capo_pinpoint.types.attribute_dimension._deserialize_json(value)
    return out
