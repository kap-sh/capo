"""Generated from Smithy shape ``com.amazonaws.context#OntologySummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.ontology_summary

OntologySummaries: TypeAlias = list[
    "capo_context.types.ontology_summary.OntologySummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> OntologySummaries:
    import capo_context.types.ontology_summary

    out: OntologySummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.ontology_summary._deserialize_cbor(item))
    return out
