"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CaseStatus``."""

from typing import Literal, TypeAlias, cast

"""The status of a case after the run's scores and rule are applied."""
CaseStatus: TypeAlias = Literal[
    "PASSED",
    "FAILED",
    "COMPLETED",
    "TARGET_ERROR",
    "TIMED_OUT",
    "NOT_SCORED",
    "NOT_RUN",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CaseStatus) -> str:
    return value


def deserialize_cbor(data: str) -> CaseStatus:
    return cast(CaseStatus, data)
