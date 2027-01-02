"""Generated from Smithy shape ``com.amazonaws.eks#PodIdentityAssociationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.pod_identity_association_summary

PodIdentityAssociationSummaries: TypeAlias = list[
    "capo_eks.types.pod_identity_association_summary.PodIdentityAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PodIdentityAssociationSummaries:
    import capo_eks.types.pod_identity_association_summary

    out: PodIdentityAssociationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_eks.types.pod_identity_association_summary._deserialize_json(item)
        )
    return out
