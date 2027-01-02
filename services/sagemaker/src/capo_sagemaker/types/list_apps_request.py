"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListAppsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.app_sort_key
    import capo_sagemaker.types.domain_id
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.sort_order
    import capo_sagemaker.types.space_name
    import capo_sagemaker.types.user_profile_name


class ListAppsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results.</p>"""
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>This parameter defines the maximum number of results that can be return in a single response. The <code>MaxResults</code> parameter is an upper bound, not a target. If there are more results available than the value specified, a <code>NextToken</code> is provided in the response. The <code>NextToken</code> indicates that the user should get the next set of results by providing this token as a part of a subsequent call. The default value for <code>MaxResults</code> is 10.</p>"""
    sort_order: NotRequired["capo_sagemaker.types.sort_order.SortOrder"]
    """<p>The sort order for the results. The default is Ascending.</p>"""
    sort_by: NotRequired["capo_sagemaker.types.app_sort_key.AppSortKey"]
    """<p>The parameter by which to sort the results. The default is CreationTime.</p>"""
    domain_id_equals: NotRequired["capo_sagemaker.types.domain_id.DomainId"]
    """<p>A parameter to search for the domain ID.</p>"""
    user_profile_name_equals: NotRequired[
        "capo_sagemaker.types.user_profile_name.UserProfileName"
    ]
    """<p>A parameter to search by user profile name. If <code>SpaceNameEquals</code> is set, then this value cannot be set.</p>"""
    space_name_equals: NotRequired["capo_sagemaker.types.space_name.SpaceName"]
    """<p>A parameter to search by space name. If <code>UserProfileNameEquals</code> is set, then this value cannot be set.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListAppsRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "sort_order" in value:
        import capo_sagemaker.types.sort_order

        out["SortOrder"] = capo_sagemaker.types.sort_order._serialize_aws_json_1_1(
            value["sort_order"]
        )
    if "sort_by" in value:
        import capo_sagemaker.types.app_sort_key

        out["SortBy"] = capo_sagemaker.types.app_sort_key._serialize_aws_json_1_1(
            value["sort_by"]
        )
    if "domain_id_equals" in value:
        out["DomainIdEquals"] = value["domain_id_equals"]
    if "user_profile_name_equals" in value:
        out["UserProfileNameEquals"] = value["user_profile_name_equals"]
    if "space_name_equals" in value:
        out["SpaceNameEquals"] = value["space_name_equals"]
    return out
