"""Generated from Smithy shape ``com.amazonaws.emr#ClusterSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.cluster_summary

ClusterSummaryList: TypeAlias = list["capo_emr.types.cluster_summary.ClusterSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ClusterSummaryList:
    import capo_emr.types.cluster_summary

    out: ClusterSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr.types.cluster_summary._deserialize_aws_json_1_1(item))
    return out
