"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsCommonFilterName``."""

from typing import Literal, TypeAlias

AnalyticsCommonFilterName: TypeAlias = Literal[
    "BotAliasId",
    "BotVersion",
    "LocaleId",
    "Modality",
    "Channel",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsCommonFilterName) -> str:
    return value
