"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentMode``."""

from typing import Literal, TypeAlias, cast

"""<p>How assessments run for an enabled framework: <code>SCHEDULED</code> runs them on a recurring schedule, and <code>CONTINUOUS</code> runs them whenever a relevant change is detected.</p>"""
AssessmentMode: TypeAlias = Literal[
    "SCHEDULED",
    "CONTINUOUS",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AssessmentMode) -> str:
    return value


def _deserialize_cbor(data: str) -> AssessmentMode:
    return cast(AssessmentMode, data)
