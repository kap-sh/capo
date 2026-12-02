"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentFilterName``."""

from typing import Literal, TypeAlias, cast

"""<p>An attribute of an assessment that <code>ListAssessments</code> can filter on.</p>"""
AssessmentFilterName: TypeAlias = Literal[
    "framework",
    "framework-version",
    "control-id",
    "assessment-id",
    "status",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssessmentFilterName) -> str:
    return value


def deserialize_cbor(data: str) -> AssessmentFilterName:
    return cast(AssessmentFilterName, data)
