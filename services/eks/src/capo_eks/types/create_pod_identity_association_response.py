"""Generated from Smithy shape ``com.amazonaws.eks#CreatePodIdentityAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.pod_identity_association


class CreatePodIdentityAssociationResponse(TypedDict, closed=True):
    association: NotRequired[
        "capo_eks.types.pod_identity_association.PodIdentityAssociation"
    ]
    """<p>The full description of your new association.</p> <p>The description includes an ID for the association. Use the ID of the association in further actions to manage the association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreatePodIdentityAssociationResponse:
    out: CreatePodIdentityAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("association") is not None:
        import capo_eks.types.pod_identity_association

        out["association"] = capo_eks.types.pod_identity_association._deserialize_json(
            data["association"]
        )
    return out
