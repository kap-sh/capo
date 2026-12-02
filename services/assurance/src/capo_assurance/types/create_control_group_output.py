"""Generated from Smithy shape ``com.amazonaws.assurance#CreateControlGroupOutput``."""

from typing_extensions import TypedDict


class CreateControlGroupOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateControlGroupOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> CreateControlGroupOutput:
    out: CreateControlGroupOutput = {}  # type: ignore[typeddict-item]
    return out
