"""Generated from Smithy shape ``com.amazonaws.context#DeleteOntologyInductionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.ontology_induction_identifier


class DeleteOntologyInductionRequest(TypedDict, closed=True):
    ontology_induction_id: (
        "capo_context.types.ontology_induction_identifier.OntologyInductionIdentifier"
    )
    """<p>The ID or Amazon Resource Name (ARN) of the ontology induction to delete.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteOntologyInductionRequest) -> dict:
    out: dict = {}
    out["ontologyInductionId"] = value["ontology_induction_id"]
    return out


def deserialize_cbor(data: dict) -> DeleteOntologyInductionRequest:
    out: DeleteOntologyInductionRequest = {}  # type: ignore[typeddict-item]
    if data.get("ontologyInductionId") is not None:
        out["ontology_induction_id"] = data["ontologyInductionId"]
    else:
        out["ontology_induction_id"] = ""
    return out
