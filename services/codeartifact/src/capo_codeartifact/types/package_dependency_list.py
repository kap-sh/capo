"""Generated from Smithy shape ``com.amazonaws.codeartifact#PackageDependencyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeartifact.types.package_dependency

PackageDependencyList: TypeAlias = list[
    "capo_codeartifact.types.package_dependency.PackageDependency"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> PackageDependencyList:
    import capo_codeartifact.types.package_dependency

    out: PackageDependencyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codeartifact.types.package_dependency.deserialize_json(item))
    return out
