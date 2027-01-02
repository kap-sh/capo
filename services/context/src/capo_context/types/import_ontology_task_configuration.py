"""Generated from Smithy shape ``com.amazonaws.context#ImportOntologyTaskConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.ontology_reference_list


class ImportOntologyTaskConfiguration(TypedDict, closed=True):
    ontologies: "capo_context.types.ontology_reference_list.OntologyReferenceList"
    """<p>The ontologies to import, in import order. Each ARN can appear only once.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ImportOntologyTaskConfiguration) -> dict:
    out: dict = {}
    import capo_context.types.ontology_reference_list

    out["ontologies"] = capo_context.types.ontology_reference_list._serialize_cbor(
        value["ontologies"]
    )
    return out
