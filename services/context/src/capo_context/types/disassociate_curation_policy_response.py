"""Generated from Smithy shape ``com.amazonaws.context#DisassociateCurationPolicyResponse``."""

from typing_extensions import TypedDict


class DisassociateCurationPolicyResponse(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DisassociateCurationPolicyResponse) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DisassociateCurationPolicyResponse:
    out: DisassociateCurationPolicyResponse = {}  # type: ignore[typeddict-item]
    return out
