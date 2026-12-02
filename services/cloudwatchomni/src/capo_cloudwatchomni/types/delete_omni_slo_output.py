"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#DeleteOmniSloOutput``."""

from typing_extensions import TypedDict


class DeleteOmniSloOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteOmniSloOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteOmniSloOutput:
    out: DeleteOmniSloOutput = {}  # type: ignore[typeddict-item]
    return out
