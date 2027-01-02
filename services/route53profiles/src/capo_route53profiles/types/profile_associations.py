"""Generated from Smithy shape ``com.amazonaws.route53profiles#ProfileAssociations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53profiles.types.profile_association

ProfileAssociations: TypeAlias = list[
    "capo_route53profiles.types.profile_association.ProfileAssociation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProfileAssociations:
    import capo_route53profiles.types.profile_association

    out: ProfileAssociations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53profiles.types.profile_association._deserialize_json(item)
        )
    return out
