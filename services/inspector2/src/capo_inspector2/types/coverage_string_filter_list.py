"""Generated from Smithy shape ``com.amazonaws.inspector2#CoverageStringFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.coverage_string_filter

CoverageStringFilterList: TypeAlias = list[
    "capo_inspector2.types.coverage_string_filter.CoverageStringFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CoverageStringFilterList) -> list:
    import capo_inspector2.types.coverage_string_filter

    out: list = []
    for item in value:
        out.append(capo_inspector2.types.coverage_string_filter._serialize_json(item))
    return out
