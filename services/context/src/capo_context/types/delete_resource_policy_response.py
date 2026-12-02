"""Generated from Smithy shape ``com.amazonaws.context#DeleteResourcePolicyResponse``."""

from typing_extensions import TypedDict


class DeleteResourcePolicyResponse(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteResourcePolicyResponse) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteResourcePolicyResponse:
    out: DeleteResourcePolicyResponse = {}  # type: ignore[typeddict-item]
    return out
