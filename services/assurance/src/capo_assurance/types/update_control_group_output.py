"""Generated from Smithy shape ``com.amazonaws.assurance#UpdateControlGroupOutput``."""

from typing_extensions import TypedDict


class UpdateControlGroupOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateControlGroupOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> UpdateControlGroupOutput:
    out: UpdateControlGroupOutput = {}  # type: ignore[typeddict-item]
    return out
