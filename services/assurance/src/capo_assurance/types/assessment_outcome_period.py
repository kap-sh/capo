"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentOutcomePeriod``."""

from typing import Literal, TypeAlias

"""<p>Width of one bucket in the returned series.</p>"""
AssessmentOutcomePeriod: TypeAlias = Literal[
    "ONE_HOUR",
    "ONE_DAY",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AssessmentOutcomePeriod) -> str:
    return value
