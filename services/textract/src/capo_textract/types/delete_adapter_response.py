"""Generated from Smithy shape ``com.amazonaws.textract#DeleteAdapterResponse``."""

from typing_extensions import TypedDict


class DeleteAdapterResponse(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteAdapterResponse:
    out: DeleteAdapterResponse = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteAdapterResponse:
    out: DeleteAdapterResponse = {}  # type: ignore[typeddict-item]
    return out
