"""Generated from Smithy shape ``com.amazonaws.eks#DeletePodIdentityAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.pod_identity_association


class DeletePodIdentityAssociationResponse(TypedDict, closed=True):
    association: NotRequired[
        "capo_eks.types.pod_identity_association.PodIdentityAssociation"
    ]
    """<p>The full description of the EKS Pod Identity association that was deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeletePodIdentityAssociationResponse:
    out: DeletePodIdentityAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("association") is not None:
        import capo_eks.types.pod_identity_association

        out["association"] = capo_eks.types.pod_identity_association._deserialize_json(
            data["association"]
        )
    return out
