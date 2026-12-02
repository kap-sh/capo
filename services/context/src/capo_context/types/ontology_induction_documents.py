"""Generated from Smithy shape ``com.amazonaws.context#OntologyInductionDocuments``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.ontology_induction_document

OntologyInductionDocuments: TypeAlias = list[
    "capo_context.types.ontology_induction_document.OntologyInductionDocument"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OntologyInductionDocuments) -> list:
    import capo_context.types.ontology_induction_document

    out: list = []
    for item in value:
        out.append(capo_context.types.ontology_induction_document.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> OntologyInductionDocuments:
    import capo_context.types.ontology_induction_document

    out: OntologyInductionDocuments = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_context.types.ontology_induction_document.deserialize_cbor(item)
        )
    return out


def redact_sensitive(value: OntologyInductionDocuments) -> list[Any]:
    import capo_context.types.ontology_induction_document

    return [
        capo_context.types.ontology_induction_document.redact_sensitive(item)
        for item in value
    ]
