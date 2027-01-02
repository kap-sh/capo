"""Generated from Smithy shape ``com.amazonaws.codeartifact#PackageGroupAllowedRepositoryUpdates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeartifact.types.package_group_allowed_repository_update
    import capo_codeartifact.types.package_group_origin_restriction_type

PackageGroupAllowedRepositoryUpdates: TypeAlias = dict[
    "capo_codeartifact.types.package_group_origin_restriction_type.PackageGroupOriginRestrictionType",
    "capo_codeartifact.types.package_group_allowed_repository_update.PackageGroupAllowedRepositoryUpdate",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PackageGroupAllowedRepositoryUpdates:
    out: PackageGroupAllowedRepositoryUpdates = {}
    for key, value in data.items():
        import capo_codeartifact.types.package_group_origin_restriction_type

        if value is None:
            continue
        import capo_codeartifact.types.package_group_allowed_repository_update

        out[
            capo_codeartifact.types.package_group_origin_restriction_type._deserialize_json(
                key
            )
        ] = capo_codeartifact.types.package_group_allowed_repository_update._deserialize_json(
            value
        )
    return out
