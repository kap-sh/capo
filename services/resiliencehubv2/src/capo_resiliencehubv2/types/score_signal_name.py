"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ScoreSignalName``."""

from typing import Literal, TypeAlias, cast

"""<p>The name of a signal that contributes to the resilience score.</p>"""
ScoreSignalName: TypeAlias = Literal[
    "FAILURE_MODE_FINDING_SEVERITY",
    "FAILURE_MODE_FINDING_RESOLUTION_RATE",
    "POLICY_ACHIEVABILITY",
    "FAILURE_MODE_ASSESSMENT_RECENCY",
    "TEST_RUN_SUCCESS_RATE",
]


# --- restJson1 ser/de ---
def serialize_json(value: ScoreSignalName) -> str:
    return value


def deserialize_json(data: str) -> ScoreSignalName:
    return cast(ScoreSignalName, data)
