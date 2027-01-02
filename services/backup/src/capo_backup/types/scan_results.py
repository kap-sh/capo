"""Generated from Smithy shape ``com.amazonaws.backup#ScanResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.scan_result

ScanResults: TypeAlias = list["capo_backup.types.scan_result.ScanResult"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ScanResults:
    import capo_backup.types.scan_result

    out: ScanResults = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup.types.scan_result._deserialize_json(item))
    return out
