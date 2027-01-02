"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AggregationRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aggregation_request

AggregationRequestList: TypeAlias = list[
    "capo_partnercentral_selling.types.aggregation_request.AggregationRequest"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AggregationRequestList) -> list:
    import capo_partnercentral_selling.types.aggregation_request

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.aggregation_request._serialize_aws_json_1_0(
                item
            )
        )
    return out
