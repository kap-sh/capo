"""Generated from Smithy shape ``com.amazonaws.connect#ContactTagMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_tag_key
    import capo_connect.types.contact_tag_value

ContactTagMap: TypeAlias = dict[
    "capo_connect.types.contact_tag_key.ContactTagKey",
    "capo_connect.types.contact_tag_value.ContactTagValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ContactTagMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> ContactTagMap:
    out: ContactTagMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
