"""Generated from Smithy shape ``com.amazonaws.inspector2#CoverageDateFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.coverage_date_filter

CoverageDateFilterList: TypeAlias = list[
    "capo_inspector2.types.coverage_date_filter.CoverageDateFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CoverageDateFilterList) -> list:
    import capo_inspector2.types.coverage_date_filter

    out: list = []
    for item in value:
        out.append(capo_inspector2.types.coverage_date_filter._serialize_json(item))
    return out
