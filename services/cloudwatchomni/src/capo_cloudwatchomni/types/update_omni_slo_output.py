"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#UpdateOmniSloOutput``."""

from typing_extensions import TypedDict


class UpdateOmniSloOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateOmniSloOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> UpdateOmniSloOutput:
    out: UpdateOmniSloOutput = {}  # type: ignore[typeddict-item]
    return out
