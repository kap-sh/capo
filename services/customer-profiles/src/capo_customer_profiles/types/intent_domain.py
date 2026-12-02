"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentDomain``."""

from typing import Literal, TypeAlias, cast

IntentDomain: TypeAlias = Literal["DEFAULT",]


# --- restJson1 ser/de ---
def serialize_json(value: IntentDomain) -> str:
    return value


def deserialize_json(data: str) -> IntentDomain:
    return cast(IntentDomain, data)
