"""Generated from Smithy shape ``com.amazonaws.acm#GetInventoryInsightsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm.types.inventory_aggregate_request_list


class GetInventoryInsightsInput(TypedDict, closed=True):
    requested_aggregates: (
        "capo_acm.types.inventory_aggregate_request_list.InventoryAggregateRequestList"
    )
    """The aggregates to return, 0 to 25 entries. CertificateCount is always returned and needs no entry, so an empty list returns CertificateCount with an empty Aggregates list. Each aggregate can appear at most once. A repeated aggregate, or an aggregate the service does not support, returns ValidationException."""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetInventoryInsightsInput) -> dict:
    out: dict = {}
    import capo_acm.types.inventory_aggregate_request_list

    out["RequestedAggregates"] = (
        capo_acm.types.inventory_aggregate_request_list._serialize_aws_json_1_1(
            value["requested_aggregates"]
        )
    )
    return out
