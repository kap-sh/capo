"""Generated from Smithy shape ``com.amazonaws.guardduty#ScanResultThreats``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.scan_result_threat

ScanResultThreats: TypeAlias = list[
    "capo_guardduty.types.scan_result_threat.ScanResultThreat"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ScanResultThreats:
    import capo_guardduty.types.scan_result_threat

    out: ScanResultThreats = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.scan_result_threat._deserialize_json(item))
    return out
