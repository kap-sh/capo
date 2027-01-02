"""Generated from Smithy shape ``com.amazonaws.datasync#DeleteLocationResponse``."""

from typing_extensions import TypedDict


class DeleteLocationResponse(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteLocationResponse:
    out: DeleteLocationResponse = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteLocationResponse:
    out: DeleteLocationResponse = {}  # type: ignore[typeddict-item]
    return out
