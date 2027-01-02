"""Generated from Smithy shape ``com.amazonaws.eks#AssociatedAccessPoliciesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.associated_access_policy

AssociatedAccessPoliciesList: TypeAlias = list[
    "capo_eks.types.associated_access_policy.AssociatedAccessPolicy"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssociatedAccessPoliciesList:
    import capo_eks.types.associated_access_policy

    out: AssociatedAccessPoliciesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.associated_access_policy._deserialize_json(item))
    return out
