"""Generated from Smithy shape ``com.amazonaws.inspector2#CisScanStatusFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.cis_scan_status_filter

CisScanStatusFilterList: TypeAlias = list[
    "capo_inspector2.types.cis_scan_status_filter.CisScanStatusFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CisScanStatusFilterList) -> list:
    import capo_inspector2.types.cis_scan_status_filter

    out: list = []
    for item in value:
        out.append(capo_inspector2.types.cis_scan_status_filter._serialize_json(item))
    return out
