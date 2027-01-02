"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListStudioLifecycleConfigsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.sort_order
    import capo_sagemaker.types.studio_lifecycle_config_app_type
    import capo_sagemaker.types.studio_lifecycle_config_name
    import capo_sagemaker.types.studio_lifecycle_config_sort_key
    import capo_sagemaker.types.timestamp


class ListStudioLifecycleConfigsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The total number of items to return in the response. If the total number of items available is more than the value specified, a <code>NextToken</code> is provided in the response. To resume pagination, provide the <code>NextToken</code> value in the as part of a subsequent call. The default value is 10.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous call to ListStudioLifecycleConfigs didn't return the full set of Lifecycle Configurations, the call returns a token for getting the next set of Lifecycle Configurations.</p>"""
    name_contains: NotRequired[
        "capo_sagemaker.types.studio_lifecycle_config_name.StudioLifecycleConfigName"
    ]
    """<p>A string in the Lifecycle Configuration name. This filter returns only Lifecycle Configurations whose name contains the specified string.</p>"""
    app_type_equals: NotRequired[
        "capo_sagemaker.types.studio_lifecycle_config_app_type.StudioLifecycleConfigAppType"
    ]
    """<p>A parameter to search for the App Type to which the Lifecycle Configuration is attached.</p>"""
    creation_time_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter that returns only Lifecycle Configurations created on or before the specified time.</p>"""
    creation_time_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter that returns only Lifecycle Configurations created on or after the specified time.</p>"""
    modified_time_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter that returns only Lifecycle Configurations modified before the specified time.</p>"""
    modified_time_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter that returns only Lifecycle Configurations modified after the specified time.</p>"""
    sort_by: NotRequired[
        "capo_sagemaker.types.studio_lifecycle_config_sort_key.StudioLifecycleConfigSortKey"
    ]
    """<p>The property used to sort results. The default value is CreationTime.</p>"""
    sort_order: NotRequired["capo_sagemaker.types.sort_order.SortOrder"]
    """<p>The sort order. The default value is Descending.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListStudioLifecycleConfigsRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "name_contains" in value:
        out["NameContains"] = value["name_contains"]
    if "app_type_equals" in value:
        import capo_sagemaker.types.studio_lifecycle_config_app_type

        out["AppTypeEquals"] = (
            capo_sagemaker.types.studio_lifecycle_config_app_type._serialize_aws_json_1_1(
                value["app_type_equals"]
            )
        )
    if "creation_time_before" in value:
        import capo_sagemaker.types.timestamp

        out["CreationTimeBefore"] = (
            capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
                value["creation_time_before"]
            )
        )
    if "creation_time_after" in value:
        import capo_sagemaker.types.timestamp

        out["CreationTimeAfter"] = (
            capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
                value["creation_time_after"]
            )
        )
    if "modified_time_before" in value:
        import capo_sagemaker.types.timestamp

        out["ModifiedTimeBefore"] = (
            capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
                value["modified_time_before"]
            )
        )
    if "modified_time_after" in value:
        import capo_sagemaker.types.timestamp

        out["ModifiedTimeAfter"] = (
            capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
                value["modified_time_after"]
            )
        )
    if "sort_by" in value:
        import capo_sagemaker.types.studio_lifecycle_config_sort_key

        out["SortBy"] = (
            capo_sagemaker.types.studio_lifecycle_config_sort_key._serialize_aws_json_1_1(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_sagemaker.types.sort_order

        out["SortOrder"] = capo_sagemaker.types.sort_order._serialize_aws_json_1_1(
            value["sort_order"]
        )
    return out
