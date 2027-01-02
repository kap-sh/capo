"""Generated from Smithy shape ``com.amazonaws.context#OntologyReferenceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.ontology_reference_summary

OntologyReferenceSummaryList: TypeAlias = list[
    "capo_context.types.ontology_reference_summary.OntologyReferenceSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> OntologyReferenceSummaryList:
    import capo_context.types.ontology_reference_summary

    out: OntologyReferenceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_context.types.ontology_reference_summary._deserialize_cbor(item)
        )
    return out
