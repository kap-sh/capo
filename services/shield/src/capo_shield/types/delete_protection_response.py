"""Generated from Smithy shape ``com.amazonaws.shield#DeleteProtectionResponse``."""

from typing_extensions import TypedDict


class DeleteProtectionResponse(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteProtectionResponse:
    out: DeleteProtectionResponse = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteProtectionResponse:
    out: DeleteProtectionResponse = {}  # type: ignore[typeddict-item]
    return out
