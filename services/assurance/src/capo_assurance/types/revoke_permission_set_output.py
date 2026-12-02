"""Generated from Smithy shape ``com.amazonaws.assurance#RevokePermissionSetOutput``."""

from typing_extensions import TypedDict


class RevokePermissionSetOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RevokePermissionSetOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> RevokePermissionSetOutput:
    out: RevokePermissionSetOutput = {}  # type: ignore[typeddict-item]
    return out
