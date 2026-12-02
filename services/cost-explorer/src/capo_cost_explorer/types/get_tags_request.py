"""Generated from Smithy shape ``com.amazonaws.costexplorer#GetTagsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cost_explorer.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cost_explorer.types.billing_view_arn
    import capo_cost_explorer.types.date_interval
    import capo_cost_explorer.types.expression
    import capo_cost_explorer.types.max_results
    import capo_cost_explorer.types.next_page_token
    import capo_cost_explorer.types.search_string
    import capo_cost_explorer.types.sort_definitions
    import capo_cost_explorer.types.tag_key


class GetTagsRequest(TypedDict, closed=True):
    search_string: NotRequired["capo_cost_explorer.types.search_string.SearchString"]
    """<p>The value that you want to search for.</p>"""
    time_period: "capo_cost_explorer.types.date_interval.DateInterval"
    """<p>The start and end dates for retrieving the dimension values. The start date is inclusive, but the end date is exclusive. For example, if <code>start</code> is <code>2017-01-01</code> and <code>end</code> is <code>2017-05-01</code>, then the cost and usage data is retrieved from <code>2017-01-01</code> up to and including <code>2017-04-30</code> but not including <code>2017-05-01</code>.</p>"""
    tag_key: NotRequired["capo_cost_explorer.types.tag_key.TagKey"]
    """<p>The key of the tag that you want to return values for.</p>"""
    filter: NotRequired["capo_cost_explorer.types.expression.Expression"]
    sort_by: NotRequired["capo_cost_explorer.types.sort_definitions.SortDefinitions"]
    """<p>The value that you want to sort the data by.</p> <p>The key represents cost and usage metrics. The following values are supported:</p> <ul> <li> <p> <code>BlendedCost</code> </p> </li> <li> <p> <code>UnblendedCost</code> </p> </li> <li> <p> <code>AmortizedCost</code> </p> </li> <li> <p> <code>NetAmortizedCost</code> </p> </li> <li> <p> <code>NetUnblendedCost</code> </p> </li> <li> <p> <code>UsageQuantity</code> </p> </li> <li> <p> <code>NormalizedUsageAmount</code> </p> </li> <li> <p> <code>BilledCost</code> </p> </li> <li> <p> <code>ContractedCost</code> </p> </li> <li> <p> <code>ListCost</code> </p> </li> <li> <p> <code>PublicEquivalentBilledCost</code> </p> </li> <li> <p> <code>PublicOnDemandCost</code> </p> </li> </ul> <p>The supported values for <code>SortOrder</code> are <code>ASCENDING</code> and <code>DESCENDING</code>.</p> <p>When you use <code>SortBy</code>, <code>NextPageToken</code> and <code>SearchString</code> aren't supported.</p>"""
    billing_view_arn: NotRequired[
        "capo_cost_explorer.types.billing_view_arn.BillingViewArn"
    ]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API.</p>"""
    max_results: NotRequired["capo_cost_explorer.types.max_results.MaxResults"]
    """<p>The maximum number of objects that are returned for this request. If MaxResults isn't specified with SortBy, the request returns 1000 results as the default value for this parameter. You can use this field only when you specify SortBy in the request. If you specify a nonzero MaxResults without SortBy, the request fails with a <code>ValidationException</code>.</p> <p>For <code>GetTags</code>, MaxResults has an upper quota of 1000.</p>"""
    next_page_token: NotRequired[
        "capo_cost_explorer.types.next_page_token.NextPageToken"
    ]
    """<p>The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetTagsRequest) -> dict:
    out: dict = {}
    if "search_string" in value:
        out["SearchString"] = value["search_string"]
    import capo_cost_explorer.types.date_interval

    out["TimePeriod"] = capo_cost_explorer.types.date_interval.serialize_aws_json_1_1(
        value["time_period"]
    )
    if "tag_key" in value:
        out["TagKey"] = value["tag_key"]
    if "filter" in value:
        import capo_cost_explorer.types.expression

        out["Filter"] = capo_cost_explorer.types.expression.serialize_aws_json_1_1(
            value["filter"]
        )
    if "sort_by" in value:
        import capo_cost_explorer.types.sort_definitions

        out["SortBy"] = (
            capo_cost_explorer.types.sort_definitions.serialize_aws_json_1_1(
                value["sort_by"]
            )
        )
    if "billing_view_arn" in value:
        out["BillingViewArn"] = value["billing_view_arn"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_page_token" in value:
        out["NextPageToken"] = value["next_page_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> GetTagsRequest:
    out: GetTagsRequest = {}  # type: ignore[typeddict-item]
    if data.get("SearchString") is not None:
        out["search_string"] = data["SearchString"]
    if data.get("TimePeriod") is not None:
        import capo_cost_explorer.types.date_interval

        out["time_period"] = (
            capo_cost_explorer.types.date_interval.deserialize_aws_json_1_1(
                data["TimePeriod"]
            )
        )
    else:
        raise DeserializationError("GetTagsRequest.time_period required")
    if data.get("TagKey") is not None:
        out["tag_key"] = data["TagKey"]
    if data.get("Filter") is not None:
        import capo_cost_explorer.types.expression

        out["filter"] = capo_cost_explorer.types.expression.deserialize_aws_json_1_1(
            data["Filter"]
        )
    if data.get("SortBy") is not None:
        import capo_cost_explorer.types.sort_definitions

        out["sort_by"] = (
            capo_cost_explorer.types.sort_definitions.deserialize_aws_json_1_1(
                data["SortBy"]
            )
        )
    if data.get("BillingViewArn") is not None:
        out["billing_view_arn"] = data["BillingViewArn"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextPageToken") is not None:
        out["next_page_token"] = data["NextPageToken"]
    return out
