"""Generated from Smithy shape ``com.amazonaws.context#CancelOntologyInductionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.ontology_induction_identifier


class CancelOntologyInductionRequest(TypedDict, closed=True):
    ontology_induction_id: (
        "capo_context.types.ontology_induction_identifier.OntologyInductionIdentifier"
    )
    """<p>The ID or Amazon Resource Name (ARN) of the ontology induction to cancel.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CancelOntologyInductionRequest) -> dict:
    out: dict = {}
    out["ontologyInductionId"] = value["ontology_induction_id"]
    return out
