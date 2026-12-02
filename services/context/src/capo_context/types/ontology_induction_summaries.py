"""Generated from Smithy shape ``com.amazonaws.context#OntologyInductionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.ontology_induction_summary

OntologyInductionSummaries: TypeAlias = list[
    "capo_context.types.ontology_induction_summary.OntologyInductionSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OntologyInductionSummaries) -> list:
    import capo_context.types.ontology_induction_summary

    out: list = []
    for item in value:
        out.append(capo_context.types.ontology_induction_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> OntologyInductionSummaries:
    import capo_context.types.ontology_induction_summary

    out: OntologyInductionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.ontology_induction_summary.deserialize_cbor(item))
    return out
