"""Generated from Smithy shape ``com.amazonaws.inspector2#CisFindingStatusFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.cis_finding_status_filter

CisFindingStatusFilterList: TypeAlias = list[
    "capo_inspector2.types.cis_finding_status_filter.CisFindingStatusFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CisFindingStatusFilterList) -> list:
    import capo_inspector2.types.cis_finding_status_filter

    out: list = []
    for item in value:
        out.append(
            capo_inspector2.types.cis_finding_status_filter._serialize_json(item)
        )
    return out
