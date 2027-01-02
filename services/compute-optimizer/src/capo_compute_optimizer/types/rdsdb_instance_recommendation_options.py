"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#RDSDBInstanceRecommendationOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.rdsdb_instance_recommendation_option

RDSDBInstanceRecommendationOptions: TypeAlias = list[
    "capo_compute_optimizer.types.rdsdb_instance_recommendation_option.RDSDBInstanceRecommendationOption"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RDSDBInstanceRecommendationOptions:
    import capo_compute_optimizer.types.rdsdb_instance_recommendation_option

    out: RDSDBInstanceRecommendationOptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.rdsdb_instance_recommendation_option._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RDSDBInstanceRecommendationOptions:
    import capo_compute_optimizer.types.rdsdb_instance_recommendation_option

    out: RDSDBInstanceRecommendationOptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.rdsdb_instance_recommendation_option._deserialize_cbor(
                item
            )
        )
    return out
