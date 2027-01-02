"""Generated from Smithy shape ``com.amazonaws.resiliencehub#ExcludeRecommendationReason``."""

from typing import Literal, TypeAlias, cast

ExcludeRecommendationReason: TypeAlias = Literal[
    "AlreadyImplemented",
    "NotRelevant",
    "ComplexityOfImplementation",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ExcludeRecommendationReason) -> str:
    return value


def _deserialize_json(data: str) -> ExcludeRecommendationReason:
    return cast(ExcludeRecommendationReason, data)
