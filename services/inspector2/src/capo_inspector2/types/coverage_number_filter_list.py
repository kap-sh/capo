"""Generated from Smithy shape ``com.amazonaws.inspector2#CoverageNumberFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.coverage_number_filter

CoverageNumberFilterList: TypeAlias = list[
    "capo_inspector2.types.coverage_number_filter.CoverageNumberFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CoverageNumberFilterList) -> list:
    import capo_inspector2.types.coverage_number_filter

    out: list = []
    for item in value:
        out.append(capo_inspector2.types.coverage_number_filter._serialize_json(item))
    return out
