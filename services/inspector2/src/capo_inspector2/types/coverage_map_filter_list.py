"""Generated from Smithy shape ``com.amazonaws.inspector2#CoverageMapFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.coverage_map_filter

CoverageMapFilterList: TypeAlias = list[
    "capo_inspector2.types.coverage_map_filter.CoverageMapFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CoverageMapFilterList) -> list:
    import capo_inspector2.types.coverage_map_filter

    out: list = []
    for item in value:
        out.append(capo_inspector2.types.coverage_map_filter._serialize_json(item))
    return out
