"""Generated from Smithy shape ``com.amazonaws.context#OntologyInductionDocuments``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.ontology_induction_document

OntologyInductionDocuments: TypeAlias = list[
    "capo_context.types.ontology_induction_document.OntologyInductionDocument"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OntologyInductionDocuments) -> list:
    import capo_context.types.ontology_induction_document

    out: list = []
    for item in value:
        out.append(capo_context.types.ontology_induction_document._serialize_cbor(item))
    return out


def _redact_sensitive(value: OntologyInductionDocuments) -> list[Any]:
    import capo_context.types.ontology_induction_document

    return [
        capo_context.types.ontology_induction_document._redact_sensitive(item)
        for item in value
    ]
