"""Generated from Smithy shape ``com.amazonaws.codeartifact#AssociatedPackageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeartifact.types.associated_package

AssociatedPackageList: TypeAlias = list[
    "capo_codeartifact.types.associated_package.AssociatedPackage"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssociatedPackageList:
    import capo_codeartifact.types.associated_package

    out: AssociatedPackageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codeartifact.types.associated_package._deserialize_json(item))
    return out
