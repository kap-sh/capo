"""Generated from Smithy shape ``com.amazonaws.transcribe#CallAnalyticsSkippedFeatureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.call_analytics_skipped_feature

CallAnalyticsSkippedFeatureList: TypeAlias = list[
    "capo_transcribe.types.call_analytics_skipped_feature.CallAnalyticsSkippedFeature"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CallAnalyticsSkippedFeatureList:
    import capo_transcribe.types.call_analytics_skipped_feature

    out: CallAnalyticsSkippedFeatureList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe.types.call_analytics_skipped_feature._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> CallAnalyticsSkippedFeatureList:
    import capo_transcribe.types.call_analytics_skipped_feature

    out: CallAnalyticsSkippedFeatureList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe.types.call_analytics_skipped_feature._deserialize_cbor(item)
        )
    return out
