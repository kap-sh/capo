"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#OrderedPhoneNumberStatus``."""

from typing import Literal, TypeAlias, cast

OrderedPhoneNumberStatus: TypeAlias = Literal[
    "Processing",
    "Acquired",
    "Failed",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> OrderedPhoneNumberStatus:
    return cast(OrderedPhoneNumberStatus, data)
