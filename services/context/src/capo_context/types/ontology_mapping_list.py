"""Generated from Smithy shape ``com.amazonaws.context#OntologyMappingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.ontology_mapping

OntologyMappingList: TypeAlias = list[
    "capo_context.types.ontology_mapping.OntologyMapping"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OntologyMappingList) -> list:
    import capo_context.types.ontology_mapping

    out: list = []
    for item in value:
        out.append(capo_context.types.ontology_mapping._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> OntologyMappingList:
    import capo_context.types.ontology_mapping

    out: OntologyMappingList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.ontology_mapping._deserialize_cbor(item))
    return out
