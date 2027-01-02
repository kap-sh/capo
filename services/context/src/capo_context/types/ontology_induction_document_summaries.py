"""Generated from Smithy shape ``com.amazonaws.context#OntologyInductionDocumentSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.ontology_induction_document_summary

OntologyInductionDocumentSummaries: TypeAlias = list[
    "capo_context.types.ontology_induction_document_summary.OntologyInductionDocumentSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> OntologyInductionDocumentSummaries:
    import capo_context.types.ontology_induction_document_summary

    out: OntologyInductionDocumentSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_context.types.ontology_induction_document_summary._deserialize_cbor(
                item
            )
        )
    return out


def _redact_sensitive(value: OntologyInductionDocumentSummaries) -> list[Any]:
    import capo_context.types.ontology_induction_document_summary

    return [
        capo_context.types.ontology_induction_document_summary._redact_sensitive(item)
        for item in value
    ]
