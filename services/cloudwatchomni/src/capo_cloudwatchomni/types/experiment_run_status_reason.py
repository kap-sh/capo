"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentRunStatusReason``."""

from typing import Literal, TypeAlias, cast

"""The reason a run ended as DID_NOT_FINISH. Present on every such run."""
ExperimentRunStatusReason: TypeAlias = Literal[
    "STOPPED",
    "RUNNER_FAILED",
    "RESULTS_WRITE_DENIED",
    "INTERNAL_ERROR",
    "RESULTS_WRITE_FAILED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ExperimentRunStatusReason) -> str:
    return value


def deserialize_cbor(data: str) -> ExperimentRunStatusReason:
    return cast(ExperimentRunStatusReason, data)
