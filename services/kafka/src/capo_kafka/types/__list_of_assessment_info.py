"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfAssessmentInfo``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.assessment_info

__listOfAssessmentInfo: TypeAlias = list[
    "capo_kafka.types.assessment_info.AssessmentInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfAssessmentInfo:
    import capo_kafka.types.assessment_info

    out: __listOfAssessmentInfo = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.assessment_info._deserialize_json(item))
    return out
