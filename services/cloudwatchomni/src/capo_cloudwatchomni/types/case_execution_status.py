"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CaseExecutionStatus``."""

from typing import Literal, TypeAlias, cast

"""The outcome of running a case or turn against the target, before scoring."""
CaseExecutionStatus: TypeAlias = Literal[
    "COMPLETED",
    "TARGET_ERROR",
    "TIMED_OUT",
    "NOT_RUN",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CaseExecutionStatus) -> str:
    return value


def deserialize_cbor(data: str) -> CaseExecutionStatus:
    return cast(CaseExecutionStatus, data)
