"""Generated from Smithy shape ``com.amazonaws.assurance#DeleteControlGroupOutput``."""

from typing_extensions import TypedDict


class DeleteControlGroupOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteControlGroupOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteControlGroupOutput:
    out: DeleteControlGroupOutput = {}  # type: ignore[typeddict-item]
    return out
