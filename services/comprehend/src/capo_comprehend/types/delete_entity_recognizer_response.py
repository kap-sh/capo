"""Generated from Smithy shape ``com.amazonaws.comprehend#DeleteEntityRecognizerResponse``."""

from typing_extensions import TypedDict


class DeleteEntityRecognizerResponse(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteEntityRecognizerResponse:
    out: DeleteEntityRecognizerResponse = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteEntityRecognizerResponse:
    out: DeleteEntityRecognizerResponse = {}  # type: ignore[typeddict-item]
    return out
