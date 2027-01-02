"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#RecommendationExportJobs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.recommendation_export_job

RecommendationExportJobs: TypeAlias = list[
    "capo_compute_optimizer.types.recommendation_export_job.RecommendationExportJob"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RecommendationExportJobs:
    import capo_compute_optimizer.types.recommendation_export_job

    out: RecommendationExportJobs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.recommendation_export_job._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RecommendationExportJobs:
    import capo_compute_optimizer.types.recommendation_export_job

    out: RecommendationExportJobs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.recommendation_export_job._deserialize_cbor(
                item
            )
        )
    return out
