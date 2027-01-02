"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#AccessList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.access

AccessList: TypeAlias = list["capo_accessanalyzer.types.access.Access"]


# --- restJson1 ser/de ---
def _serialize_json(value: AccessList) -> list:
    import capo_accessanalyzer.types.access

    out: list = []
    for item in value:
        out.append(capo_accessanalyzer.types.access._serialize_json(item))
    return out
