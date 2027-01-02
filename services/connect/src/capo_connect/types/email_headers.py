"""Generated from Smithy shape ``com.amazonaws.connect#EmailHeaders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.email_header_type
    import capo_connect.types.email_header_value

EmailHeaders: TypeAlias = dict[
    "capo_connect.types.email_header_type.EmailHeaderType",
    "capo_connect.types.email_header_value.EmailHeaderValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: EmailHeaders) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_connect.types.email_header_type

        out[capo_connect.types.email_header_type._serialize_json(key)] = value
    return out
