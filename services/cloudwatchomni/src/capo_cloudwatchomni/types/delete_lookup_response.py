"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#DeleteLookupResponse``."""

from typing_extensions import TypedDict


class DeleteLookupResponse(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteLookupResponse) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteLookupResponse:
    out: DeleteLookupResponse = {}  # type: ignore[typeddict-item]
    return out
