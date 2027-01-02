"""Generated from Smithy shape ``com.amazonaws.chatbot#AssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chatbot.types.association_listing

AssociationList: TypeAlias = list[
    "capo_chatbot.types.association_listing.AssociationListing"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssociationList:
    import capo_chatbot.types.association_listing

    out: AssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chatbot.types.association_listing._deserialize_json(item))
    return out
