"""Generated from Smithy shape ``com.amazonaws.apiportal#ProductFailureReason``."""

from typing import Literal, TypeAlias, cast

"""Reason a product's rules could not be fully applied, present only when `status` is `FAILED`. New reasons may be added over time, so clients MUST treat any unrecognized value as `UNKNOWN` and fall back to generic handling."""
ProductFailureReason: TypeAlias = Literal[
    "API_PAGE_ATTACHED",
    "EVALUATION_ERROR",
]


# --- restJson1 ser/de ---
def serialize_json(value: ProductFailureReason) -> str:
    return value


def deserialize_json(data: str) -> ProductFailureReason:
    return cast(ProductFailureReason, data)
