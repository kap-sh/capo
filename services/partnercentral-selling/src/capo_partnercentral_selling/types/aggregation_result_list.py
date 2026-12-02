"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AggregationResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aggregation_result

AggregationResultList: TypeAlias = list[
    "capo_partnercentral_selling.types.aggregation_result.AggregationResult"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AggregationResultList) -> list:
    import capo_partnercentral_selling.types.aggregation_result

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.aggregation_result.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> AggregationResultList:
    import capo_partnercentral_selling.types.aggregation_result

    out: AggregationResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.aggregation_result.deserialize_aws_json_1_0(
                item
            )
        )
    return out
