"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#DependencyInsightsErrorCode``."""

from typing import Literal, TypeAlias, cast

DependencyInsightsErrorCode: TypeAlias = Literal[
    "INSUFFICIENT_DATA",
    "LLM_GENERATION_FAILED",
    "INTERNAL_ERROR",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DependencyInsightsErrorCode:
    return cast(DependencyInsightsErrorCode, data)
