"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListFeatureGroupsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.feature_group_max_results
    import capo_sagemaker.types.feature_group_name_contains
    import capo_sagemaker.types.feature_group_sort_by
    import capo_sagemaker.types.feature_group_sort_order
    import capo_sagemaker.types.feature_group_status
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.offline_store_status_value


class ListFeatureGroupsRequest(TypedDict, closed=True):
    name_contains: NotRequired[
        "capo_sagemaker.types.feature_group_name_contains.FeatureGroupNameContains"
    ]
    """<p>A string that partially matches one or more <code>FeatureGroup</code>s names. Filters <code>FeatureGroup</code>s by name. </p>"""
    feature_group_status_equals: NotRequired[
        "capo_sagemaker.types.feature_group_status.FeatureGroupStatus"
    ]
    """<p>A <code>FeatureGroup</code> status. Filters by <code>FeatureGroup</code> status. </p>"""
    offline_store_status_equals: NotRequired[
        "capo_sagemaker.types.offline_store_status_value.OfflineStoreStatusValue"
    ]
    """<p>An <code>OfflineStore</code> status. Filters by <code>OfflineStore</code> status. </p>"""
    creation_time_after: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>Use this parameter to search for <code>FeatureGroups</code>s created after a specific date and time.</p>"""
    creation_time_before: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>Use this parameter to search for <code>FeatureGroups</code>s created before a specific date and time.</p>"""
    sort_order: NotRequired[
        "capo_sagemaker.types.feature_group_sort_order.FeatureGroupSortOrder"
    ]
    """<p>The order in which feature groups are listed.</p>"""
    sort_by: NotRequired[
        "capo_sagemaker.types.feature_group_sort_by.FeatureGroupSortBy"
    ]
    """<p>The value on which the feature group list is sorted.</p>"""
    max_results: NotRequired[
        "capo_sagemaker.types.feature_group_max_results.FeatureGroupMaxResults"
    ]
    """<p>The maximum number of results returned by <code>ListFeatureGroups</code>.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token to resume pagination of <code>ListFeatureGroups</code> results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListFeatureGroupsRequest) -> dict:
    out: dict = {}
    if "name_contains" in value:
        out["NameContains"] = value["name_contains"]
    if "feature_group_status_equals" in value:
        import capo_sagemaker.types.feature_group_status

        out["FeatureGroupStatusEquals"] = (
            capo_sagemaker.types.feature_group_status._serialize_aws_json_1_1(
                value["feature_group_status_equals"]
            )
        )
    if "offline_store_status_equals" in value:
        import capo_sagemaker.types.offline_store_status_value

        out["OfflineStoreStatusEquals"] = (
            capo_sagemaker.types.offline_store_status_value._serialize_aws_json_1_1(
                value["offline_store_status_equals"]
            )
        )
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
    if "sort_order" in value:
        import capo_sagemaker.types.feature_group_sort_order

        out["SortOrder"] = (
            capo_sagemaker.types.feature_group_sort_order._serialize_aws_json_1_1(
                value["sort_order"]
            )
        )
    if "sort_by" in value:
        import capo_sagemaker.types.feature_group_sort_by

        out["SortBy"] = (
            capo_sagemaker.types.feature_group_sort_by._serialize_aws_json_1_1(
                value["sort_by"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
