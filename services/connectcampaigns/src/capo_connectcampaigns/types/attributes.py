"""Generated from Smithy shape ``com.amazonaws.connectcampaigns#Attributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcampaigns.types.attribute_name
    import capo_connectcampaigns.types.attribute_value

Attributes: TypeAlias = dict[
    "capo_connectcampaigns.types.attribute_name.AttributeName",
    "capo_connectcampaigns.types.attribute_value.AttributeValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: Attributes) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
