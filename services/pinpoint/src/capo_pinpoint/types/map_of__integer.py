"""Generated from Smithy shape ``com.amazonaws.pinpoint#MapOf__integer``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.__integer
    import capo_pinpoint.types.__string

MapOf__integer: TypeAlias = dict[
    "capo_pinpoint.types.__string.__string", "capo_pinpoint.types.__integer.__integer"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MapOf__integer:
    out: MapOf__integer = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
