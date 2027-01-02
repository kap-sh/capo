"""Generated from Smithy shape ``com.amazonaws.qbusiness#Retrievers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.retriever

Retrievers: TypeAlias = list["capo_qbusiness.types.retriever.Retriever"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Retrievers:
    import capo_qbusiness.types.retriever

    out: Retrievers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.retriever._deserialize_json(item))
    return out
