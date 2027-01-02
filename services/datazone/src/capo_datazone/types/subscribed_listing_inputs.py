"""Generated from Smithy shape ``com.amazonaws.datazone#SubscribedListingInputs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.subscribed_listing_input

SubscribedListingInputs: TypeAlias = list[
    "capo_datazone.types.subscribed_listing_input.SubscribedListingInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SubscribedListingInputs) -> list:
    import capo_datazone.types.subscribed_listing_input

    out: list = []
    for item in value:
        out.append(capo_datazone.types.subscribed_listing_input._serialize_json(item))
    return out
