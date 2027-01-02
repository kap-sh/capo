"""Generated from Smithy shape ``com.amazonaws.chime#LicenseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime.types.license

LicenseList: TypeAlias = list["capo_chime.types.license.License"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LicenseList:
    import capo_chime.types.license

    out: LicenseList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime.types.license._deserialize_json(item))
    return out
