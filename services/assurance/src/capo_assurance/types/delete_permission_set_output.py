"""Generated from Smithy shape ``com.amazonaws.assurance#DeletePermissionSetOutput``."""

from typing_extensions import TypedDict


class DeletePermissionSetOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeletePermissionSetOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeletePermissionSetOutput:
    out: DeletePermissionSetOutput = {}  # type: ignore[typeddict-item]
    return out
