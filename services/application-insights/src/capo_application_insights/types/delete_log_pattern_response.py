"""Generated from Smithy shape ``com.amazonaws.applicationinsights#DeleteLogPatternResponse``."""

from typing_extensions import TypedDict


class DeleteLogPatternResponse(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteLogPatternResponse:
    out: DeleteLogPatternResponse = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteLogPatternResponse:
    out: DeleteLogPatternResponse = {}  # type: ignore[typeddict-item]
    return out
