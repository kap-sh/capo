"""Generated from Smithy shape ``com.amazonaws.networkmanager#RouteAnalysisCompletionResultCode``."""

from typing import Literal, TypeAlias, cast

RouteAnalysisCompletionResultCode: TypeAlias = Literal[
    "CONNECTED",
    "NOT_CONNECTED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RouteAnalysisCompletionResultCode:
    return cast(RouteAnalysisCompletionResultCode, data)
