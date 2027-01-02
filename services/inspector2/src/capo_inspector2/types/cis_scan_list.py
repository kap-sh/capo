"""Generated from Smithy shape ``com.amazonaws.inspector2#CisScanList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.cis_scan

CisScanList: TypeAlias = list["capo_inspector2.types.cis_scan.CisScan"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CisScanList:
    import capo_inspector2.types.cis_scan

    out: CisScanList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.cis_scan._deserialize_json(item))
    return out
