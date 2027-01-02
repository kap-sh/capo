"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsIntentStageFilterName``."""

from typing import Literal, TypeAlias

AnalyticsIntentStageFilterName: TypeAlias = Literal[
    "BotAliasId",
    "BotVersion",
    "LocaleId",
    "Modality",
    "Channel",
    "SessionId",
    "OriginatingRequestId",
    "IntentName",
    "IntentStageName",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsIntentStageFilterName) -> str:
    return value
