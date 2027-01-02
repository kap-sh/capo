"""Generated from Smithy shape ``com.amazonaws.costexplorer#GetApproximateUsageRecordsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.approximate_usage_records_per_service
    import capo_cost_explorer.types.date_interval
    import capo_cost_explorer.types.non_negative_long


class GetApproximateUsageRecordsResponse(TypedDict, closed=True):
    services: NotRequired[
        "capo_cost_explorer.types.approximate_usage_records_per_service.ApproximateUsageRecordsPerService"
    ]
    """<p>The service metadata for the service or services in the response.</p>"""
    total_records: "capo_cost_explorer.types.non_negative_long.NonNegativeLong"
    """<p>The total number of usage records for all services in the services list.</p>"""
    lookback_period: NotRequired["capo_cost_explorer.types.date_interval.DateInterval"]
    """<p>The lookback period that's used for the estimation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetApproximateUsageRecordsResponse:
    out: GetApproximateUsageRecordsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Services") is not None:
        import capo_cost_explorer.types.approximate_usage_records_per_service

        out["services"] = (
            capo_cost_explorer.types.approximate_usage_records_per_service._deserialize_aws_json_1_1(
                data["Services"]
            )
        )
    if data.get("TotalRecords") is not None:
        out["total_records"] = data["TotalRecords"]
    else:
        out["total_records"] = 0
    if data.get("LookbackPeriod") is not None:
        import capo_cost_explorer.types.date_interval

        out["lookback_period"] = (
            capo_cost_explorer.types.date_interval._deserialize_aws_json_1_1(
                data["LookbackPeriod"]
            )
        )
    return out
