"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentOutcomePeriod``."""

from typing import Literal, TypeAlias, cast

"""<p>Width of one bucket in the returned series.</p>"""
AssessmentOutcomePeriod: TypeAlias = Literal[
    "ONE_HOUR",
    "ONE_DAY",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssessmentOutcomePeriod) -> str:
    return value


def deserialize_cbor(data: str) -> AssessmentOutcomePeriod:
    return cast(AssessmentOutcomePeriod, data)
