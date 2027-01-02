"""Generated from Smithy shape ``com.amazonaws.backup#ScanFindings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.scan_finding

ScanFindings: TypeAlias = list["capo_backup.types.scan_finding.ScanFinding"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ScanFindings:
    import capo_backup.types.scan_finding

    out: ScanFindings = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup.types.scan_finding._deserialize_json(item))
    return out
