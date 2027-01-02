"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsSessionFilterName``."""

from typing import Literal, TypeAlias

AnalyticsSessionFilterName: TypeAlias = Literal[
    "BotAliasId",
    "BotVersion",
    "LocaleId",
    "Modality",
    "Channel",
    "Duration",
    "ConversationEndState",
    "SessionId",
    "OriginatingRequestId",
    "IntentPath",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsSessionFilterName) -> str:
    return value
