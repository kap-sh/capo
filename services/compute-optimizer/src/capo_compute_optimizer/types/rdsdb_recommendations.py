"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#RDSDBRecommendations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.rdsdb_recommendation

RDSDBRecommendations: TypeAlias = list[
    "capo_compute_optimizer.types.rdsdb_recommendation.RDSDBRecommendation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RDSDBRecommendations:
    import capo_compute_optimizer.types.rdsdb_recommendation

    out: RDSDBRecommendations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.rdsdb_recommendation._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RDSDBRecommendations:
    import capo_compute_optimizer.types.rdsdb_recommendation

    out: RDSDBRecommendations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.rdsdb_recommendation._deserialize_cbor(item)
        )
    return out
