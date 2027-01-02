"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#DeleteRecommendationPreferencesResponse``."""

from typing_extensions import TypedDict


class DeleteRecommendationPreferencesResponse(TypedDict, closed=True):
    pass


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DeleteRecommendationPreferencesResponse:
    out: DeleteRecommendationPreferencesResponse = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteRecommendationPreferencesResponse:
    out: DeleteRecommendationPreferencesResponse = {}  # type: ignore[typeddict-item]
    return out
