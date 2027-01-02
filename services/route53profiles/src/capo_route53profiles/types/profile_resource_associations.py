"""Generated from Smithy shape ``com.amazonaws.route53profiles#ProfileResourceAssociations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53profiles.types.profile_resource_association

ProfileResourceAssociations: TypeAlias = list[
    "capo_route53profiles.types.profile_resource_association.ProfileResourceAssociation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProfileResourceAssociations:
    import capo_route53profiles.types.profile_resource_association

    out: ProfileResourceAssociations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53profiles.types.profile_resource_association._deserialize_json(
                item
            )
        )
    return out
