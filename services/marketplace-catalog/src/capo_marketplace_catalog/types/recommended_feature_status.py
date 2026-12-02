"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#RecommendedFeatureStatus``."""

from typing import Literal, TypeAlias, cast

RecommendedFeatureStatus: TypeAlias = Literal[
    "PASS",
    "FAIL",
]


# --- restJson1 ser/de ---
def serialize_json(value: RecommendedFeatureStatus) -> str:
    return value


def deserialize_json(data: str) -> RecommendedFeatureStatus:
    return cast(RecommendedFeatureStatus, data)
