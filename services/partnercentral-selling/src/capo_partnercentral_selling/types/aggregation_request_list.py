"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AggregationRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aggregation_request

AggregationRequestList: TypeAlias = list[
    "capo_partnercentral_selling.types.aggregation_request.AggregationRequest"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AggregationRequestList) -> list:
    import capo_partnercentral_selling.types.aggregation_request

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.aggregation_request.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> AggregationRequestList:
    import capo_partnercentral_selling.types.aggregation_request

    out: AggregationRequestList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.aggregation_request.deserialize_aws_json_1_0(
                item
            )
        )
    return out
