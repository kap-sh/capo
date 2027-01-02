"""Generated from Smithy shape ``com.amazonaws.configservice#PendingAggregationRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.pending_aggregation_request

PendingAggregationRequestList: TypeAlias = list[
    "capo_config_service.types.pending_aggregation_request.PendingAggregationRequest"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PendingAggregationRequestList:
    import capo_config_service.types.pending_aggregation_request

    out: PendingAggregationRequestList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.pending_aggregation_request._deserialize_aws_json_1_1(
                item
            )
        )
    return out
