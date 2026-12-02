"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfAssessmentFinding``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.assessment_finding

__listOfAssessmentFinding: TypeAlias = list[
    "capo_kafka.types.assessment_finding.AssessmentFinding"
]


# --- restJson1 ser/de ---
def serialize_json(value: __listOfAssessmentFinding) -> list:
    import capo_kafka.types.assessment_finding

    out: list = []
    for item in value:
        out.append(capo_kafka.types.assessment_finding.serialize_json(item))
    return out


def deserialize_json(data: list) -> __listOfAssessmentFinding:
    import capo_kafka.types.assessment_finding

    out: __listOfAssessmentFinding = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.assessment_finding.deserialize_json(item))
    return out
