"""Generated from Smithy shape ``com.amazonaws.assurance#UpdateControlOutput``."""

from typing_extensions import TypedDict


class UpdateControlOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateControlOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> UpdateControlOutput:
    out: UpdateControlOutput = {}  # type: ignore[typeddict-item]
    return out
