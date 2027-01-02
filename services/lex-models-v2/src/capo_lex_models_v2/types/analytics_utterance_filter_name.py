"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsUtteranceFilterName``."""

from typing import Literal, TypeAlias

AnalyticsUtteranceFilterName: TypeAlias = Literal[
    "BotAliasId",
    "BotVersion",
    "LocaleId",
    "Modality",
    "Channel",
    "SessionId",
    "OriginatingRequestId",
    "UtteranceState",
    "UtteranceText",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsUtteranceFilterName) -> str:
    return value
