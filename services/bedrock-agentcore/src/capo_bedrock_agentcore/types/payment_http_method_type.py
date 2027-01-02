"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PaymentHttpMethodType``."""

from typing import Literal, TypeAlias

PaymentHttpMethodType: TypeAlias = Literal[
    "GET",
    "POST",
    "PUT",
    "DELETE",
    "PATCH",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PaymentHttpMethodType) -> str:
    return value
