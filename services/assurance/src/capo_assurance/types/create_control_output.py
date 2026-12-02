"""Generated from Smithy shape ``com.amazonaws.assurance#CreateControlOutput``."""

from typing_extensions import TypedDict


class CreateControlOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateControlOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> CreateControlOutput:
    out: CreateControlOutput = {}  # type: ignore[typeddict-item]
    return out
