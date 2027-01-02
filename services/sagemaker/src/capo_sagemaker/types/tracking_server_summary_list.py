"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrackingServerSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.tracking_server_summary

TrackingServerSummaryList: TypeAlias = list[
    "capo_sagemaker.types.tracking_server_summary.TrackingServerSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TrackingServerSummaryList:
    import capo_sagemaker.types.tracking_server_summary

    out: TrackingServerSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.tracking_server_summary._deserialize_aws_json_1_1(item)
        )
    return out
