"""Generated from Smithy shape ``com.amazonaws.sesv2#RecommendationEventType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a recommendation event. <code>EVIDENCE</code> records what Amazon SES observed. <code>ACTION</code> records a decision or a change. <code>OUTCOME</code> records what Amazon SES observed after a change.</p>"""
RecommendationEventType: TypeAlias = Literal[
    "EVIDENCE",
    "ACTION",
    "OUTCOME",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RecommendationEventType) -> str:
    return value


def _deserialize_json(data: str) -> RecommendationEventType:
    return cast(RecommendationEventType, data)
