"""Generated from Smithy shape ``com.amazonaws.context#DeleteOntologyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.ontology_identifier


class DeleteOntologyRequest(TypedDict, closed=True):
    ontology_id: "capo_context.types.ontology_identifier.OntologyIdentifier"
    """<p>The ontology to delete, by its ID or ARN. ListOntologies and GetOntology return its ARN.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteOntologyRequest) -> dict:
    out: dict = {}
    out["ontologyId"] = value["ontology_id"]
    return out


def deserialize_cbor(data: dict) -> DeleteOntologyRequest:
    out: DeleteOntologyRequest = {}  # type: ignore[typeddict-item]
    if data.get("ontologyId") is not None:
        out["ontology_id"] = data["ontologyId"]
    else:
        out["ontology_id"] = ""
    return out
