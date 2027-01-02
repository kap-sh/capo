"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#RDSDBStorageRecommendationOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.rdsdb_storage_recommendation_option

RDSDBStorageRecommendationOptions: TypeAlias = list[
    "capo_compute_optimizer.types.rdsdb_storage_recommendation_option.RDSDBStorageRecommendationOption"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RDSDBStorageRecommendationOptions:
    import capo_compute_optimizer.types.rdsdb_storage_recommendation_option

    out: RDSDBStorageRecommendationOptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.rdsdb_storage_recommendation_option._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RDSDBStorageRecommendationOptions:
    import capo_compute_optimizer.types.rdsdb_storage_recommendation_option

    out: RDSDBStorageRecommendationOptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.rdsdb_storage_recommendation_option._deserialize_cbor(
                item
            )
        )
    return out
