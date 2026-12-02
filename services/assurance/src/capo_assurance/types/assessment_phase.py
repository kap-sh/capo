"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentPhase``."""

from typing import Literal, TypeAlias, cast

"""<p>The phase of the assessment run that a journal record belongs to. Your code should handle values that aren't listed.</p>"""
AssessmentPhase: TypeAlias = Literal[
    "gathering_context",
    "evaluating",
    "auditor",
    "finalising",
    "needs_input",
    "failed",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssessmentPhase) -> str:
    return value


def deserialize_cbor(data: str) -> AssessmentPhase:
    return cast(AssessmentPhase, data)
