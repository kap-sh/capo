"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentTrigger``."""

from typing import Literal, TypeAlias, cast

"""<p>The event that started an assessment. The <code>trigger</code> field of the <code>StartAssessment</code> event in your AWS CloudTrail logs has the same value. Valid values:</p> <ul> <li> <p> <code>DETECTED_CHANGE</code> – A relevant change to your resources.</p> </li> <li> <p> <code>SCHEDULE</code> – The framework's assessment schedule.</p> </li> <li> <p> <code>USER_ACTION</code> – A <code>StartAssessment</code> call.</p> </li> </ul>"""
AssessmentTrigger: TypeAlias = Literal[
    "SCHEDULE",
    "DETECTED_CHANGE",
    "USER_ACTION",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssessmentTrigger) -> str:
    return value


def deserialize_cbor(data: str) -> AssessmentTrigger:
    return cast(AssessmentTrigger, data)
