"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The state of an assessment. The <code>outcomePercentage</code> field holds the compliance score. Valid values:</p> <ul> <li> <p> <code>ERROR</code> – The assessment failed for a reason that you can't fix on your own.</p> </li> <li> <p> <code>FINISHED</code> – The assessment finished with a score of 100 and no open tasks.</p> </li> <li> <p> <code>IN_PROGRESS</code> – The assessment is running.</p> </li> <li> <p> <code>NEEDS_ATTENTION</code> – The assessment finished with a score below 100 and has open tasks.</p> </li> <li> <p> <code>NOT_APPLICABLE</code> – The control doesn't apply, because your scope has no resources of its target type. This status isn't a score of 0.</p> </li> <li> <p> <code>SCHEDULED</code> – The assessment is queued and hasn't started.</p> </li> <li> <p> <code>USER_ERROR</code> – The assessment couldn't finish for a reason that you can fix, such as missing permissions or configuration. This status isn't a score of 0.</p> </li> </ul>"""
AssessmentStatus: TypeAlias = Literal[
    "SCHEDULED",
    "IN_PROGRESS",
    "NEEDS_ATTENTION",
    "FINISHED",
    "NOT_APPLICABLE",
    "ERROR",
    "USER_ERROR",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssessmentStatus) -> str:
    return value


def deserialize_cbor(data: str) -> AssessmentStatus:
    return cast(AssessmentStatus, data)
