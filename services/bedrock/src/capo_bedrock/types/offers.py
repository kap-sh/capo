"""Generated from Smithy shape ``com.amazonaws.bedrock#Offers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.offer

Offers: TypeAlias = list["capo_bedrock.types.offer.Offer"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Offers:
    import capo_bedrock.types.offer

    out: Offers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.offer._deserialize_json(item))
    return out
