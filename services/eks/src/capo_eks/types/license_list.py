"""Generated from Smithy shape ``com.amazonaws.eks#LicenseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.license

LicenseList: TypeAlias = list["capo_eks.types.license.License"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LicenseList:
    import capo_eks.types.license

    out: LicenseList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.license._deserialize_json(item))
    return out
