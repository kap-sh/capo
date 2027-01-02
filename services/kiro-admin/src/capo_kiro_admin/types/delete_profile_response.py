"""Generated from Smithy shape ``com.amazonaws.kiroadmin#DeleteProfileResponse``."""

from typing_extensions import TypedDict


class DeleteProfileResponse(TypedDict, closed=True):
    pass


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DeleteProfileResponse:
    out: DeleteProfileResponse = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteProfileResponse:
    out: DeleteProfileResponse = {}  # type: ignore[typeddict-item]
    return out
