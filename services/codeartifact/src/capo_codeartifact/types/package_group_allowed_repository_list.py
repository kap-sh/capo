"""Generated from Smithy shape ``com.amazonaws.codeartifact#PackageGroupAllowedRepositoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeartifact.types.package_group_allowed_repository

PackageGroupAllowedRepositoryList: TypeAlias = list[
    "capo_codeartifact.types.package_group_allowed_repository.PackageGroupAllowedRepository"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PackageGroupAllowedRepositoryList) -> list:
    import capo_codeartifact.types.package_group_allowed_repository

    out: list = []
    for item in value:
        out.append(
            capo_codeartifact.types.package_group_allowed_repository._serialize_json(
                item
            )
        )
    return out
