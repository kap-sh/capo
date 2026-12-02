"""Generated from Smithy shape ``com.amazonaws.context#DeleteConnectionResponse``."""

from typing_extensions import TypedDict


class DeleteConnectionResponse(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteConnectionResponse) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteConnectionResponse:
    out: DeleteConnectionResponse = {}  # type: ignore[typeddict-item]
    return out
