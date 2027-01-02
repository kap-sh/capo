"""Generated from Smithy shape ``com.amazonaws.workdocs#SignedHeaderMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workdocs.types.header_name_type
    import capo_workdocs.types.header_value_type

SignedHeaderMap: TypeAlias = dict[
    "capo_workdocs.types.header_name_type.HeaderNameType",
    "capo_workdocs.types.header_value_type.HeaderValueType",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SignedHeaderMap:
    out: SignedHeaderMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
