"""Generated from Smithy shape ``com.amazonaws.assurance#DeleteControlOutput``."""

from typing_extensions import TypedDict


class DeleteControlOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteControlOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteControlOutput:
    out: DeleteControlOutput = {}  # type: ignore[typeddict-item]
    return out
