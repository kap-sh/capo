"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentRunStatus``."""

from typing import Literal, TypeAlias, cast

"""The status of a run. COMPLETED and DID_NOT_FINISH are terminal; STOPPING occurs only for hosted runs."""
ExperimentRunStatus: TypeAlias = Literal[
    "RUNNING",
    "STOPPING",
    "COMPLETED",
    "DID_NOT_FINISH",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ExperimentRunStatus) -> str:
    return value


def deserialize_cbor(data: str) -> ExperimentRunStatus:
    return cast(ExperimentRunStatus, data)
