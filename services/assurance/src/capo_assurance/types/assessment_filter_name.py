"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentFilterName``."""

from typing import Literal, TypeAlias

"""<p>An attribute of an assessment that <code>ListAssessments</code> can filter on.</p>"""
AssessmentFilterName: TypeAlias = Literal[
    "framework",
    "framework-version",
    "control-id",
    "assessment-id",
    "status",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AssessmentFilterName) -> str:
    return value
