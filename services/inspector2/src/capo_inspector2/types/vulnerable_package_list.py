"""Generated from Smithy shape ``com.amazonaws.inspector2#VulnerablePackageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.vulnerable_package

VulnerablePackageList: TypeAlias = list[
    "capo_inspector2.types.vulnerable_package.VulnerablePackage"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VulnerablePackageList:
    import capo_inspector2.types.vulnerable_package

    out: VulnerablePackageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.vulnerable_package._deserialize_json(item))
    return out
