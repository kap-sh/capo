"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CaseExecutionStatus``."""

from typing import Literal, TypeAlias

"""The outcome of running a case or turn against the target, before scoring."""
CaseExecutionStatus: TypeAlias = Literal[
    "COMPLETED",
    "TARGET_ERROR",
    "TIMED_OUT",
    "NOT_RUN",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CaseExecutionStatus) -> str:
    return value
