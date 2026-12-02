"""Generated from Smithy shape ``com.amazonaws.assurance#TagResourceOutput``."""

from typing_extensions import TypedDict


class TagResourceOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TagResourceOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> TagResourceOutput:
    out: TagResourceOutput = {}  # type: ignore[typeddict-item]
    return out
