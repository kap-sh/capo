"""Generated from Smithy shape ``com.amazonaws.omics#FormatToHeader``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.format_to_header_key

FormatToHeader: TypeAlias = dict[
    "capo_omics.types.format_to_header_key.FormatToHeaderKey", "str"
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: FormatToHeader) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> FormatToHeader:
    out: FormatToHeader = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
