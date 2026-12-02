"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#VerdictReasonCode``."""

from typing import Literal, TypeAlias, cast

"""The reason for a run's verdict."""
VerdictReasonCode: TypeAlias = Literal[
    "PASSED",
    "NOT_SCORED_RATE_ABOVE_MAX",
    "PASS_RATE_BELOW_MIN",
    "AVERAGE_BELOW_MIN",
    "AVERAGE_ABOVE_MAX",
    "STOPPED",
    "RUNNER_FAILED",
    "RESULTS_WRITE_DENIED",
    "INTERNAL_ERROR",
    "BELOW_CONTROL",
    "REGRESSED_CASES_ABOVE_MAX",
    "FIXED_CASES_BELOW_MIN",
    "UNPAIRED_CASE_RATE_ABOVE_MAX",
    "SCORE_REGRESSED",
    "CONTROL_DID_NOT_FINISH",
    "RESULTS_WRITE_FAILED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: VerdictReasonCode) -> str:
    return value


def deserialize_cbor(data: str) -> VerdictReasonCode:
    return cast(VerdictReasonCode, data)
