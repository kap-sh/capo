"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ServiceScoreEventType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a score event, which is the cause of the change in the score.</p>"""
ServiceScoreEventType: TypeAlias = Literal[
    "FAILURE_MODE_ASSESSMENT_COMPLETED",
    "FAILURE_MODE_FINDING_CHANGED",
    "TEST_RUN_COMPLETED",
    "FAILURE_MODE_ASSESSMENT_RECENCY_THRESHOLD_CROSSED",
    "SCORING_CONFIGURATION_CHANGED",
]


# --- restJson1 ser/de ---
def serialize_json(value: ServiceScoreEventType) -> str:
    return value


def deserialize_json(data: str) -> ServiceScoreEventType:
    return cast(ServiceScoreEventType, data)
