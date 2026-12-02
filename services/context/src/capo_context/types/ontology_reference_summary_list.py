"""Generated from Smithy shape ``com.amazonaws.context#OntologyReferenceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.ontology_reference_summary

OntologyReferenceSummaryList: TypeAlias = list[
    "capo_context.types.ontology_reference_summary.OntologyReferenceSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OntologyReferenceSummaryList) -> list:
    import capo_context.types.ontology_reference_summary

    out: list = []
    for item in value:
        out.append(capo_context.types.ontology_reference_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> OntologyReferenceSummaryList:
    import capo_context.types.ontology_reference_summary

    out: OntologyReferenceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.ontology_reference_summary.deserialize_cbor(item))
    return out
