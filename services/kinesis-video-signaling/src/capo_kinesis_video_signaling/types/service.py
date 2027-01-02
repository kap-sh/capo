"""Generated from Smithy shape ``com.amazonaws.kinesisvideosignaling#Service``."""

from typing import Literal, TypeAlias

Service: TypeAlias = Literal["TURN",]


# --- restJson1 ser/de ---
def _serialize_json(value: Service) -> str:
    return value
