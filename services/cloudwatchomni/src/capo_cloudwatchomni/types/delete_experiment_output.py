"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#DeleteExperimentOutput``."""

from typing_extensions import TypedDict


class DeleteExperimentOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteExperimentOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteExperimentOutput:
    out: DeleteExperimentOutput = {}  # type: ignore[typeddict-item]
    return out
