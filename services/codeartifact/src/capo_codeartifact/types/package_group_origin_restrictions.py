"""Generated from Smithy shape ``com.amazonaws.codeartifact#PackageGroupOriginRestrictions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeartifact.types.package_group_origin_restriction
    import capo_codeartifact.types.package_group_origin_restriction_type

PackageGroupOriginRestrictions: TypeAlias = dict[
    "capo_codeartifact.types.package_group_origin_restriction_type.PackageGroupOriginRestrictionType",
    "capo_codeartifact.types.package_group_origin_restriction.PackageGroupOriginRestriction",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PackageGroupOriginRestrictions:
    out: PackageGroupOriginRestrictions = {}
    for key, value in data.items():
        import capo_codeartifact.types.package_group_origin_restriction_type

        if value is None:
            continue
        import capo_codeartifact.types.package_group_origin_restriction

        out[
            capo_codeartifact.types.package_group_origin_restriction_type._deserialize_json(
                key
            )
        ] = capo_codeartifact.types.package_group_origin_restriction._deserialize_json(
            value
        )
    return out
