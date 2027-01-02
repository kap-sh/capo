"""Generated from Smithy shape ``com.amazonaws.context#CitationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.citation

CitationList: TypeAlias = list["capo_context.types.citation.Citation"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> CitationList:
    import capo_context.types.citation

    out: CitationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.citation._deserialize_cbor(item))
    return out
