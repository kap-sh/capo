"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#RecommendationLanguage``."""

from typing import Literal, TypeAlias

RecommendationLanguage: TypeAlias = Literal[
    "en",
    "ja",
    "zh",
    "fr",
    "de",
    "ko",
    "zh_TW",
    "it",
    "es",
    "pt_BR",
    "id",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RecommendationLanguage) -> str:
    return value
