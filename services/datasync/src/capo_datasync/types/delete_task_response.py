"""Generated from Smithy shape ``com.amazonaws.datasync#DeleteTaskResponse``."""

from typing_extensions import TypedDict


class DeleteTaskResponse(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteTaskResponse:
    out: DeleteTaskResponse = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteTaskResponse:
    out: DeleteTaskResponse = {}  # type: ignore[typeddict-item]
    return out
