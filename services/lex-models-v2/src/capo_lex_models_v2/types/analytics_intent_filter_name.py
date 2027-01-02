"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsIntentFilterName``."""

from typing import Literal, TypeAlias

AnalyticsIntentFilterName: TypeAlias = Literal[
    "BotAliasId",
    "BotVersion",
    "LocaleId",
    "Modality",
    "Channel",
    "SessionId",
    "OriginatingRequestId",
    "IntentName",
    "IntentEndState",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsIntentFilterName) -> str:
    return value
