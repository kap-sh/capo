"""Generated from Smithy shape ``com.amazonaws.keyspaces#DeleteTableResponse``."""

from typing_extensions import TypedDict


class DeleteTableResponse(TypedDict, closed=True):
    pass


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DeleteTableResponse:
    out: DeleteTableResponse = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteTableResponse:
    out: DeleteTableResponse = {}  # type: ignore[typeddict-item]
    return out
