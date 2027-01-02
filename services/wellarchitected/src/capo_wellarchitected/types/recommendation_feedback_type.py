"""Generated from Smithy shape ``com.amazonaws.wellarchitected#RecommendationFeedbackType``."""

from typing import Literal, TypeAlias

"""<p>The type of feedback provided for a recommendation.</p>"""
RecommendationFeedbackType: TypeAlias = Literal[
    "USEFUL",
    "NOT_USEFUL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RecommendationFeedbackType) -> str:
    return value
