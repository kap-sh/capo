"""Generated from Smithy shape ``com.amazonaws.cleanrooms#GetCollaborationIdNamespaceAssociationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.collaboration_id_namespace_association


class GetCollaborationIdNamespaceAssociationOutput(TypedDict, closed=True):
    collaboration_id_namespace_association: "capo_cleanrooms.types.collaboration_id_namespace_association.CollaborationIdNamespaceAssociation"
    """<p>The ID namespace association that you requested.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCollaborationIdNamespaceAssociationOutput:
    out: GetCollaborationIdNamespaceAssociationOutput = {}  # type: ignore[typeddict-item]
    if data.get("collaborationIdNamespaceAssociation") is not None:
        import capo_cleanrooms.types.collaboration_id_namespace_association

        out["collaboration_id_namespace_association"] = (
            capo_cleanrooms.types.collaboration_id_namespace_association._deserialize_json(
                data["collaborationIdNamespaceAssociation"]
            )
        )
    else:
        raise DeserializationError(
            "GetCollaborationIdNamespaceAssociationOutput.collaboration_id_namespace_association required"
        )
    return out
