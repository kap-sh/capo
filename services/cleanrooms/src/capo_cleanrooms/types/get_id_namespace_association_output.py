"""Generated from Smithy shape ``com.amazonaws.cleanrooms#GetIdNamespaceAssociationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.id_namespace_association


class GetIdNamespaceAssociationOutput(TypedDict, closed=True):
    id_namespace_association: (
        "capo_cleanrooms.types.id_namespace_association.IdNamespaceAssociation"
    )
    """<p>The ID namespace association that you requested.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetIdNamespaceAssociationOutput:
    out: GetIdNamespaceAssociationOutput = {}  # type: ignore[typeddict-item]
    if data.get("idNamespaceAssociation") is not None:
        import capo_cleanrooms.types.id_namespace_association

        out["id_namespace_association"] = (
            capo_cleanrooms.types.id_namespace_association._deserialize_json(
                data["idNamespaceAssociation"]
            )
        )
    else:
        raise DeserializationError(
            "GetIdNamespaceAssociationOutput.id_namespace_association required"
        )
    return out
