"""Generated from Smithy shape ``com.amazonaws.context#DeleteCurationPolicyResponse``."""

from typing_extensions import TypedDict


class DeleteCurationPolicyResponse(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteCurationPolicyResponse) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteCurationPolicyResponse:
    out: DeleteCurationPolicyResponse = {}  # type: ignore[typeddict-item]
    return out
