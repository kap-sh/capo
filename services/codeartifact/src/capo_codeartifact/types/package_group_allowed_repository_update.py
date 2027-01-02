"""Generated from Smithy shape ``com.amazonaws.codeartifact#PackageGroupAllowedRepositoryUpdate``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeartifact.types.package_group_allowed_repository_update_type
    import capo_codeartifact.types.repository_name_list

PackageGroupAllowedRepositoryUpdate: TypeAlias = dict[
    "capo_codeartifact.types.package_group_allowed_repository_update_type.PackageGroupAllowedRepositoryUpdateType",
    "capo_codeartifact.types.repository_name_list.RepositoryNameList",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PackageGroupAllowedRepositoryUpdate:
    out: PackageGroupAllowedRepositoryUpdate = {}
    for key, value in data.items():
        import capo_codeartifact.types.package_group_allowed_repository_update_type

        if value is None:
            continue
        import capo_codeartifact.types.repository_name_list

        out[
            capo_codeartifact.types.package_group_allowed_repository_update_type._deserialize_json(
                key
            )
        ] = capo_codeartifact.types.repository_name_list._deserialize_json(value)
    return out
