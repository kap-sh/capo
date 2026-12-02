"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentRunSource``."""

from typing import Literal, TypeAlias, cast

"""How a run's cases are executed."""
ExperimentRunSource: TypeAlias = Literal[
    "REPORTED",
    "HOSTED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ExperimentRunSource) -> str:
    return value


def deserialize_cbor(data: str) -> ExperimentRunSource:
    return cast(ExperimentRunSource, data)
