"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#RDSDBRecommendationFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.rdsdb_recommendation_filter

RDSDBRecommendationFilters: TypeAlias = list[
    "capo_compute_optimizer.types.rdsdb_recommendation_filter.RDSDBRecommendationFilter"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RDSDBRecommendationFilters) -> list:
    import capo_compute_optimizer.types.rdsdb_recommendation_filter

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer.types.rdsdb_recommendation_filter._serialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RDSDBRecommendationFilters) -> list:
    import capo_compute_optimizer.types.rdsdb_recommendation_filter

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer.types.rdsdb_recommendation_filter._serialize_cbor(
                item
            )
        )
    return out
