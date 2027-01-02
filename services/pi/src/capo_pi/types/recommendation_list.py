"""Generated from Smithy shape ``com.amazonaws.pi#RecommendationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_pi.types.recommendation

RecommendationList: TypeAlias = list["capo_pi.types.recommendation.Recommendation"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RecommendationList:
    import capo_pi.types.recommendation

    out: RecommendationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pi.types.recommendation._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RecommendationList:
    import capo_pi.types.recommendation

    out: RecommendationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pi.types.recommendation._deserialize_cbor(item))
    return out


def _redact_sensitive(value: RecommendationList) -> list[Any]:
    import capo_pi.types.recommendation

    return [capo_pi.types.recommendation._redact_sensitive(item) for item in value]
