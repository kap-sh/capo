"""Generated from Smithy shape ``com.amazonaws.context#OntologyMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.ontology_identifier


class OntologyMapping(TypedDict, closed=True):
    ontology_id: "capo_context.types.ontology_identifier.OntologyIdentifier"
    """<p>The ontology that this mapping targets, by its ID or ARN.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OntologyMapping) -> dict:
    out: dict = {}
    out["ontologyId"] = value["ontology_id"]
    return out


def _deserialize_cbor(data: dict) -> OntologyMapping:
    out: OntologyMapping = {}  # type: ignore[typeddict-item]
    if data.get("ontologyId") is not None:
        out["ontology_id"] = data["ontologyId"]
    else:
        out["ontology_id"] = ""
    return out
