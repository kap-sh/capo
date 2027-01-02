"""Generated from Smithy shape ``com.amazonaws.qconnect#Headers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.non_empty_string

Headers: TypeAlias = dict[
    "capo_qconnect.types.non_empty_string.NonEmptyString",
    "capo_qconnect.types.non_empty_string.NonEmptyString",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Headers:
    out: Headers = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
