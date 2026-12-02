"""Generated from Smithy shape ``com.amazonaws.context#OntologyReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.ontology_reference

OntologyReferenceList: TypeAlias = list[
    "capo_context.types.ontology_reference.OntologyReference"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OntologyReferenceList) -> list:
    import capo_context.types.ontology_reference

    out: list = []
    for item in value:
        out.append(capo_context.types.ontology_reference.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> OntologyReferenceList:
    import capo_context.types.ontology_reference

    out: OntologyReferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.ontology_reference.deserialize_cbor(item))
    return out
