"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#IntentState``."""

from typing import Literal, TypeAlias, cast

IntentState: TypeAlias = Literal[
    "Failed",
    "Fulfilled",
    "InProgress",
    "ReadyForFulfillment",
    "Waiting",
    "FulfillmentInProgress",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> IntentState:
    return cast(IntentState, data)
