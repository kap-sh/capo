"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#GetCustomerAccountStatisticsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aggregation_result_list


class GetCustomerAccountStatisticsResponse(TypedDict, closed=True):
    total_count: "int"
    """<p>The total number of customer accounts that match the filter.</p>"""
    aggregations: NotRequired[
        "capo_partnercentral_selling.types.aggregation_result_list.AggregationResultList"
    ]
    """<p>The results of the aggregations, in the order that you requested them.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetCustomerAccountStatisticsResponse) -> dict:
    out: dict = {}
    out["TotalCount"] = value["total_count"]
    if "aggregations" in value:
        import capo_partnercentral_selling.types.aggregation_result_list

        out["Aggregations"] = (
            capo_partnercentral_selling.types.aggregation_result_list.serialize_aws_json_1_0(
                value["aggregations"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> GetCustomerAccountStatisticsResponse:
    out: GetCustomerAccountStatisticsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TotalCount") is not None:
        out["total_count"] = data["TotalCount"]
    else:
        out["total_count"] = 0
    if data.get("Aggregations") is not None:
        import capo_partnercentral_selling.types.aggregation_result_list

        out["aggregations"] = (
            capo_partnercentral_selling.types.aggregation_result_list.deserialize_aws_json_1_0(
                data["Aggregations"]
            )
        )
    return out
