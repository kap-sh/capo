"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CaseStatusReason``."""

from typing import Literal, TypeAlias, cast

"""The reason a case has its status. The caller reports TARGET_INVOKE_ERROR or TARGET_RESPONSE_INVALID with TARGET_ERROR, TURN_TIME_LIMIT with TIMED_OUT, and RUN_STOPPED with NOT_RUN, TARGET_ERROR, or TIMED_OUT. The service sets the other reasons with NOT_SCORED."""
CaseStatusReason: TypeAlias = Literal[
    "TARGET_INVOKE_ERROR",
    "TARGET_RESPONSE_INVALID",
    "TURN_TIME_LIMIT",
    "RUN_STOPPED",
    "SCORING_THROTTLED",
    "SCORING_ERROR",
    "EVALUATOR_ERROR",
    "SPANS_MISSING",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CaseStatusReason) -> str:
    return value


def _deserialize_cbor(data: str) -> CaseStatusReason:
    return cast(CaseStatusReason, data)
