"""Generated from Smithy shape ``com.amazonaws.guardduty#Scans``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.scan

Scans: TypeAlias = list["capo_guardduty.types.scan.Scan"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> Scans:
    import capo_guardduty.types.scan

    out: Scans = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.scan.deserialize_json(item))
    return out
