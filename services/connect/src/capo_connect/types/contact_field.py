"""Generated from Smithy shape ``com.amazonaws.connect#ContactField``."""

from typing import Literal, TypeAlias

ContactField: TypeAlias = Literal[
    "CUSTOMER_ENDPOINT",
    "ADDITIONAL_EMAIL_RECIPIENTS",
    "EMAIL_SUBJECT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContactField) -> str:
    return value
