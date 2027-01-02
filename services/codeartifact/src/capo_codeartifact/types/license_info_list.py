"""Generated from Smithy shape ``com.amazonaws.codeartifact#LicenseInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeartifact.types.license_info

LicenseInfoList: TypeAlias = list["capo_codeartifact.types.license_info.LicenseInfo"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LicenseInfoList:
    import capo_codeartifact.types.license_info

    out: LicenseInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codeartifact.types.license_info._deserialize_json(item))
    return out
