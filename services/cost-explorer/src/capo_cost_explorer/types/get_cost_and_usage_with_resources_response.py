"""Generated from Smithy shape ``com.amazonaws.costexplorer#GetCostAndUsageWithResourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.dimension_values_with_attributes_list
    import capo_cost_explorer.types.group_definitions
    import capo_cost_explorer.types.next_page_token
    import capo_cost_explorer.types.results_by_time


class GetCostAndUsageWithResourcesResponse(TypedDict, closed=True):
    next_page_token: NotRequired[
        "capo_cost_explorer.types.next_page_token.NextPageToken"
    ]
    """<p>The token for the next set of retrievable results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size.</p>"""
    group_definitions: NotRequired[
        "capo_cost_explorer.types.group_definitions.GroupDefinitions"
    ]
    """<p>The groups that are specified by the <code>Filter</code> or <code>GroupBy</code> parameters in the request.</p>"""
    results_by_time: NotRequired[
        "capo_cost_explorer.types.results_by_time.ResultsByTime"
    ]
    """<p>The time period that's covered by the results in the response.</p>"""
    dimension_value_attributes: NotRequired[
        "capo_cost_explorer.types.dimension_values_with_attributes_list.DimensionValuesWithAttributesList"
    ]
    """<p>The attributes that apply to a specific dimension value. For example, if the value is a linked account, the attribute is that account name.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetCostAndUsageWithResourcesResponse:
    out: GetCostAndUsageWithResourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextPageToken") is not None:
        out["next_page_token"] = data["NextPageToken"]
    if data.get("GroupDefinitions") is not None:
        import capo_cost_explorer.types.group_definitions

        out["group_definitions"] = (
            capo_cost_explorer.types.group_definitions._deserialize_aws_json_1_1(
                data["GroupDefinitions"]
            )
        )
    if data.get("ResultsByTime") is not None:
        import capo_cost_explorer.types.results_by_time

        out["results_by_time"] = (
            capo_cost_explorer.types.results_by_time._deserialize_aws_json_1_1(
                data["ResultsByTime"]
            )
        )
    if data.get("DimensionValueAttributes") is not None:
        import capo_cost_explorer.types.dimension_values_with_attributes_list

        out["dimension_value_attributes"] = (
            capo_cost_explorer.types.dimension_values_with_attributes_list._deserialize_aws_json_1_1(
                data["DimensionValueAttributes"]
            )
        )
    return out
