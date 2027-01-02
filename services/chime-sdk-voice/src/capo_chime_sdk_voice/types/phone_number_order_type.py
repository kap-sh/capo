"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PhoneNumberOrderType``."""

from typing import Literal, TypeAlias, cast

PhoneNumberOrderType: TypeAlias = Literal[
    "New",
    "Porting",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> PhoneNumberOrderType:
    return cast(PhoneNumberOrderType, data)
