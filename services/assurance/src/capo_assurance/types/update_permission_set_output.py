"""Generated from Smithy shape ``com.amazonaws.assurance#UpdatePermissionSetOutput``."""

from typing_extensions import TypedDict


class UpdatePermissionSetOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdatePermissionSetOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> UpdatePermissionSetOutput:
    out: UpdatePermissionSetOutput = {}  # type: ignore[typeddict-item]
    return out
