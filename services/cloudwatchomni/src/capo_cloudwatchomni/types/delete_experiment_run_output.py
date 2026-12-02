"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#DeleteExperimentRunOutput``."""

from typing_extensions import TypedDict


class DeleteExperimentRunOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteExperimentRunOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteExperimentRunOutput:
    out: DeleteExperimentRunOutput = {}  # type: ignore[typeddict-item]
    return out
