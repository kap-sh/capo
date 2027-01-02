"""Generated from Smithy shape ``com.amazonaws.sagemaker#SearchRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cross_account_filter_option
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.resource_property_name
    import capo_sagemaker.types.resource_type
    import capo_sagemaker.types.search_expression
    import capo_sagemaker.types.search_sort_order
    import capo_sagemaker.types.visibility_conditions_list


class SearchRequest(TypedDict, closed=True):
    resource: NotRequired["capo_sagemaker.types.resource_type.ResourceType"]
    """<p>The name of the SageMaker resource to search for.</p>"""
    search_expression: NotRequired[
        "capo_sagemaker.types.search_expression.SearchExpression"
    ]
    """<p>A Boolean conditional statement. Resources must satisfy this condition to be included in search results. You must provide at least one subexpression, filter, or nested filter. The maximum number of recursive <code>SubExpressions</code>, <code>NestedFilters</code>, and <code>Filters</code> that can be included in a <code>SearchExpression</code> object is 50.</p>"""
    sort_by: NotRequired[
        "capo_sagemaker.types.resource_property_name.ResourcePropertyName"
    ]
    """<p>The name of the resource property used to sort the <code>SearchResults</code>. The default is <code>LastModifiedTime</code>.</p>"""
    sort_order: NotRequired["capo_sagemaker.types.search_sort_order.SearchSortOrder"]
    """<p>How <code>SearchResults</code> are ordered. Valid values are <code>Ascending</code> or <code>Descending</code>. The default is <code>Descending</code>.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If more than <code>MaxResults</code> resources match the specified <code>SearchExpression</code>, the response includes a <code>NextToken</code>. The <code>NextToken</code> can be passed to the next <code>SearchRequest</code> to continue retrieving results.</p>"""
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The maximum number of results to return.</p>"""
    cross_account_filter_option: NotRequired[
        "capo_sagemaker.types.cross_account_filter_option.CrossAccountFilterOption"
    ]
    """<p> A cross account filter option. When the value is <code>"CrossAccount"</code> the search results will only include resources made discoverable to you from other accounts. When the value is <code>"SameAccount"</code> or <code>null</code> the search results will only include resources from your account. Default is <code>null</code>. For more information on searching for resources made discoverable to your account, see <a href="https://docs.aws.amazon.com/sagemaker/latest/dg/feature-store-cross-account-discoverability-use.html"> Search discoverable resources</a> in the SageMaker Developer Guide. The maximum number of <code>ResourceCatalog</code>s viewable is 1000. </p>"""
    visibility_conditions: NotRequired[
        "capo_sagemaker.types.visibility_conditions_list.VisibilityConditionsList"
    ]
    """<p> Limits the results of your search request to the resources that you can access. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SearchRequest) -> dict:
    out: dict = {}
    if "resource" in value:
        import capo_sagemaker.types.resource_type

        out["Resource"] = capo_sagemaker.types.resource_type._serialize_aws_json_1_1(
            value["resource"]
        )
    if "search_expression" in value:
        import capo_sagemaker.types.search_expression

        out["SearchExpression"] = (
            capo_sagemaker.types.search_expression._serialize_aws_json_1_1(
                value["search_expression"]
            )
        )
    if "sort_by" in value:
        out["SortBy"] = value["sort_by"]
    if "sort_order" in value:
        import capo_sagemaker.types.search_sort_order

        out["SortOrder"] = (
            capo_sagemaker.types.search_sort_order._serialize_aws_json_1_1(
                value["sort_order"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "cross_account_filter_option" in value:
        import capo_sagemaker.types.cross_account_filter_option

        out["CrossAccountFilterOption"] = (
            capo_sagemaker.types.cross_account_filter_option._serialize_aws_json_1_1(
                value["cross_account_filter_option"]
            )
        )
    if "visibility_conditions" in value:
        import capo_sagemaker.types.visibility_conditions_list

        out["VisibilityConditions"] = (
            capo_sagemaker.types.visibility_conditions_list._serialize_aws_json_1_1(
                value["visibility_conditions"]
            )
        )
    return out
