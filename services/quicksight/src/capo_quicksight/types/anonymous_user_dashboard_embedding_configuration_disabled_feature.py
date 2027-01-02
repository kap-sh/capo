"""Generated from Smithy shape ``com.amazonaws.quicksight#AnonymousUserDashboardEmbeddingConfigurationDisabledFeature``."""

from typing import Literal, TypeAlias

AnonymousUserDashboardEmbeddingConfigurationDisabledFeature: TypeAlias = Literal[
    "SHARED_VIEW",
]


# --- restJson1 ser/de ---
def _serialize_json(
    value: AnonymousUserDashboardEmbeddingConfigurationDisabledFeature,
) -> str:
    return value
