"""Generated from Smithy shape ``com.amazonaws.inspector2#CisScanResultDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.cis_scan_result_details

CisScanResultDetailsList: TypeAlias = list[
    "capo_inspector2.types.cis_scan_result_details.CisScanResultDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CisScanResultDetailsList:
    import capo_inspector2.types.cis_scan_result_details

    out: CisScanResultDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_inspector2.types.cis_scan_result_details._deserialize_json(item)
        )
    return out
