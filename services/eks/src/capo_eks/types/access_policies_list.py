"""Generated from Smithy shape ``com.amazonaws.eks#AccessPoliciesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.access_policy

AccessPoliciesList: TypeAlias = list["capo_eks.types.access_policy.AccessPolicy"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccessPoliciesList:
    import capo_eks.types.access_policy

    out: AccessPoliciesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.access_policy._deserialize_json(item))
    return out
