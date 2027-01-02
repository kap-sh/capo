"""Generated from Smithy shape ``com.amazonaws.qconnect#FilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.filter

FilterList: TypeAlias = list["capo_qconnect.types.filter.Filter"]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterList) -> list:
    import capo_qconnect.types.filter

    out: list = []
    for item in value:
        out.append(capo_qconnect.types.filter._serialize_json(item))
    return out
