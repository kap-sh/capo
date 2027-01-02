"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListModelPackageGroupsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.cross_account_filter_option
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.model_package_group_sort_by
    import capo_sagemaker.types.name_contains
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.sort_order


class ListModelPackageGroupsInput(TypedDict, closed=True):
    creation_time_after: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>A filter that returns only model groups created after the specified time.</p>"""
    creation_time_before: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>A filter that returns only model groups created before the specified time.</p>"""
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in the response.</p>"""
    name_contains: NotRequired["capo_sagemaker.types.name_contains.NameContains"]
    """<p>A string in the model group name. This filter returns only model groups whose name contains the specified string.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the result of the previous <code>ListModelPackageGroups</code> request was truncated, the response includes a <code>NextToken</code>. To retrieve the next set of model groups, use the token in the next request.</p>"""
    sort_by: NotRequired[
        "capo_sagemaker.types.model_package_group_sort_by.ModelPackageGroupSortBy"
    ]
    """<p>The field to sort results by. The default is <code>CreationTime</code>.</p>"""
    sort_order: NotRequired["capo_sagemaker.types.sort_order.SortOrder"]
    """<p>The sort order for results. The default is <code>Ascending</code>.</p>"""
    cross_account_filter_option: NotRequired[
        "capo_sagemaker.types.cross_account_filter_option.CrossAccountFilterOption"
    ]
    """<p>A filter that returns either model groups shared with you or model groups in your own account. When the value is <code>CrossAccount</code>, the results show the resources made discoverable to you from other accounts. When the value is <code>SameAccount</code> or <code>null</code>, the results show resources from your account. The default is <code>SameAccount</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListModelPackageGroupsInput) -> dict:
    out: dict = {}
    if "creation_time_after" in value:
        import capo_sagemaker.types.creation_time

        out["CreationTimeAfter"] = (
            capo_sagemaker.types.creation_time._serialize_aws_json_1_1(
                value["creation_time_after"]
            )
        )
    if "creation_time_before" in value:
        import capo_sagemaker.types.creation_time

        out["CreationTimeBefore"] = (
            capo_sagemaker.types.creation_time._serialize_aws_json_1_1(
                value["creation_time_before"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "name_contains" in value:
        out["NameContains"] = value["name_contains"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "sort_by" in value:
        import capo_sagemaker.types.model_package_group_sort_by

        out["SortBy"] = (
            capo_sagemaker.types.model_package_group_sort_by._serialize_aws_json_1_1(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_sagemaker.types.sort_order

        out["SortOrder"] = capo_sagemaker.types.sort_order._serialize_aws_json_1_1(
            value["sort_order"]
        )
    if "cross_account_filter_option" in value:
        import capo_sagemaker.types.cross_account_filter_option

        out["CrossAccountFilterOption"] = (
            capo_sagemaker.types.cross_account_filter_option._serialize_aws_json_1_1(
                value["cross_account_filter_option"]
            )
        )
    return out
