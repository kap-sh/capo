"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#RequestHeaderMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguru_security.types.header_key
    import capo_codeguru_security.types.header_value

RequestHeaderMap: TypeAlias = dict[
    "capo_codeguru_security.types.header_key.HeaderKey",
    "capo_codeguru_security.types.header_value.HeaderValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RequestHeaderMap:
    out: RequestHeaderMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
