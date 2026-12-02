"""Generated from Smithy shape ``com.amazonaws.costexplorer#GetSavingsPlansUtilizationDetailsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cost_explorer.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cost_explorer.types.date_interval
    import capo_cost_explorer.types.next_page_token
    import capo_cost_explorer.types.savings_plans_utilization_aggregates
    import capo_cost_explorer.types.savings_plans_utilization_details


class GetSavingsPlansUtilizationDetailsResponse(TypedDict, closed=True):
    savings_plans_utilization_details: "capo_cost_explorer.types.savings_plans_utilization_details.SavingsPlansUtilizationDetails"
    """<p>Retrieves a single daily or monthly Savings Plans utilization rate and details for your account.</p>"""
    total: NotRequired[
        "capo_cost_explorer.types.savings_plans_utilization_aggregates.SavingsPlansUtilizationAggregates"
    ]
    """<p>The total Savings Plans utilization for the Savings Plans in this page of results. <code>Total</code> covers only the current page, not the whole query. If the response includes a <code>NextToken</code>, add <code>TotalCommitment</code> and <code>UsedCommitment</code> across all pages, and then compute the utilization percentage from those sums.</p>"""
    time_period: "capo_cost_explorer.types.date_interval.DateInterval"
    """<p>The time period that the response covers. <code>End</code> can be earlier than the <code>End</code> date in the request if utilization data isn't complete for the whole period.</p>"""
    next_token: NotRequired["capo_cost_explorer.types.next_page_token.NextPageToken"]
    """<p>The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetSavingsPlansUtilizationDetailsResponse) -> dict:
    out: dict = {}
    import capo_cost_explorer.types.savings_plans_utilization_details

    out["SavingsPlansUtilizationDetails"] = (
        capo_cost_explorer.types.savings_plans_utilization_details.serialize_aws_json_1_1(
            value["savings_plans_utilization_details"]
        )
    )
    if "total" in value:
        import capo_cost_explorer.types.savings_plans_utilization_aggregates

        out["Total"] = (
            capo_cost_explorer.types.savings_plans_utilization_aggregates.serialize_aws_json_1_1(
                value["total"]
            )
        )
    import capo_cost_explorer.types.date_interval

    out["TimePeriod"] = capo_cost_explorer.types.date_interval.serialize_aws_json_1_1(
        value["time_period"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> GetSavingsPlansUtilizationDetailsResponse:
    out: GetSavingsPlansUtilizationDetailsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SavingsPlansUtilizationDetails") is not None:
        import capo_cost_explorer.types.savings_plans_utilization_details

        out["savings_plans_utilization_details"] = (
            capo_cost_explorer.types.savings_plans_utilization_details.deserialize_aws_json_1_1(
                data["SavingsPlansUtilizationDetails"]
            )
        )
    else:
        out["savings_plans_utilization_details"] = []
    if data.get("Total") is not None:
        import capo_cost_explorer.types.savings_plans_utilization_aggregates

        out["total"] = (
            capo_cost_explorer.types.savings_plans_utilization_aggregates.deserialize_aws_json_1_1(
                data["Total"]
            )
        )
    if data.get("TimePeriod") is not None:
        import capo_cost_explorer.types.date_interval

        out["time_period"] = (
            capo_cost_explorer.types.date_interval.deserialize_aws_json_1_1(
                data["TimePeriod"]
            )
        )
    else:
        raise DeserializationError(
            "GetSavingsPlansUtilizationDetailsResponse.time_period required"
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
