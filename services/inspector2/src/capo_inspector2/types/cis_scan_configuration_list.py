"""Generated from Smithy shape ``com.amazonaws.inspector2#CisScanConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.cis_scan_configuration

CisScanConfigurationList: TypeAlias = list[
    "capo_inspector2.types.cis_scan_configuration.CisScanConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CisScanConfigurationList:
    import capo_inspector2.types.cis_scan_configuration

    out: CisScanConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.cis_scan_configuration._deserialize_json(item))
    return out
