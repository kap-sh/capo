"""Generated from Smithy shape ``com.amazonaws.transcribe#DeleteCallAnalyticsJobResponse``."""

from typing_extensions import TypedDict


class DeleteCallAnalyticsJobResponse(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteCallAnalyticsJobResponse:
    out: DeleteCallAnalyticsJobResponse = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteCallAnalyticsJobResponse:
    out: DeleteCallAnalyticsJobResponse = {}  # type: ignore[typeddict-item]
    return out
