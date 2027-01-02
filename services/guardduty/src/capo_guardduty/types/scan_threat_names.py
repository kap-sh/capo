"""Generated from Smithy shape ``com.amazonaws.guardduty#ScanThreatNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.scan_threat_name

ScanThreatNames: TypeAlias = list[
    "capo_guardduty.types.scan_threat_name.ScanThreatName"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ScanThreatNames:
    import capo_guardduty.types.scan_threat_name

    out: ScanThreatNames = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.scan_threat_name._deserialize_json(item))
    return out
