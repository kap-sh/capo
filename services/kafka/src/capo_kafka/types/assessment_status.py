"""Generated from Smithy shape ``com.amazonaws.kafka#AssessmentStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The lifecycle status of an assessment.</p>"""
AssessmentStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "COMPLETE",
    "FAILED",
    "DELETING",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AssessmentStatus:
    return cast(AssessmentStatus, data)
