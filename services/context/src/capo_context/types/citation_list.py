"""Generated from Smithy shape ``com.amazonaws.context#CitationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.citation

CitationList: TypeAlias = list["capo_context.types.citation.Citation"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CitationList) -> list:
    import capo_context.types.citation

    out: list = []
    for item in value:
        out.append(capo_context.types.citation.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> CitationList:
    import capo_context.types.citation

    out: CitationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.citation.deserialize_cbor(item))
    return out
