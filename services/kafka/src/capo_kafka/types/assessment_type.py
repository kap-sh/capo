"""Generated from Smithy shape ``com.amazonaws.kafka#AssessmentType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of assessment to perform.</p>"""
AssessmentType: TypeAlias = Literal["UPDATE_BROKER_TYPE",]


# --- restJson1 ser/de ---
def serialize_json(value: AssessmentType) -> str:
    return value


def deserialize_json(data: str) -> AssessmentType:
    return cast(AssessmentType, data)
