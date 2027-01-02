"""Generated from Smithy shape ``com.amazonaws.context#OntologyInductionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.ontology_induction_summary

OntologyInductionSummaries: TypeAlias = list[
    "capo_context.types.ontology_induction_summary.OntologyInductionSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> OntologyInductionSummaries:
    import capo_context.types.ontology_induction_summary

    out: OntologyInductionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_context.types.ontology_induction_summary._deserialize_cbor(item)
        )
    return out
