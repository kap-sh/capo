"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListInferenceComponentsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.endpoint_name
    import capo_sagemaker.types.inference_component_name_contains
    import capo_sagemaker.types.inference_component_sort_key
    import capo_sagemaker.types.inference_component_status
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.order_key
    import capo_sagemaker.types.pagination_token
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.variant_name


class ListInferenceComponentsInput(TypedDict, closed=True):
    sort_by: NotRequired[
        "capo_sagemaker.types.inference_component_sort_key.InferenceComponentSortKey"
    ]
    """<p>The field by which to sort the inference components in the response. The default is <code>CreationTime</code>.</p>"""
    sort_order: NotRequired["capo_sagemaker.types.order_key.OrderKey"]
    """<p>The sort order for results. The default is <code>Descending</code>.</p>"""
    next_token: NotRequired["capo_sagemaker.types.pagination_token.PaginationToken"]
    """<p>A token that you use to get the next set of results following a truncated response. If the response to the previous request was truncated, that response provides the value for this token.</p>"""
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The maximum number of inference components to return in the response. This value defaults to 10.</p>"""
    name_contains: NotRequired[
        "capo_sagemaker.types.inference_component_name_contains.InferenceComponentNameContains"
    ]
    """<p>Filters the results to only those inference components with a name that contains the specified string.</p>"""
    creation_time_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Filters the results to only those inference components that were created before the specified time.</p>"""
    creation_time_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Filters the results to only those inference components that were created after the specified time.</p>"""
    last_modified_time_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Filters the results to only those inference components that were updated before the specified time.</p>"""
    last_modified_time_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Filters the results to only those inference components that were updated after the specified time.</p>"""
    status_equals: NotRequired[
        "capo_sagemaker.types.inference_component_status.InferenceComponentStatus"
    ]
    """<p>Filters the results to only those inference components with the specified status.</p>"""
    endpoint_name_equals: NotRequired["capo_sagemaker.types.endpoint_name.EndpointName"]
    """<p>An endpoint name to filter the listed inference components. The response includes only those inference components that are hosted at the specified endpoint.</p>"""
    variant_name_equals: NotRequired["capo_sagemaker.types.variant_name.VariantName"]
    """<p>A production variant name to filter the listed inference components. The response includes only those inference components that are hosted at the specified variant.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListInferenceComponentsInput) -> dict:
    out: dict = {}
    if "sort_by" in value:
        import capo_sagemaker.types.inference_component_sort_key

        out["SortBy"] = (
            capo_sagemaker.types.inference_component_sort_key._serialize_aws_json_1_1(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_sagemaker.types.order_key

        out["SortOrder"] = capo_sagemaker.types.order_key._serialize_aws_json_1_1(
            value["sort_order"]
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "name_contains" in value:
        out["NameContains"] = value["name_contains"]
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
    if "last_modified_time_before" in value:
        import capo_sagemaker.types.timestamp

        out["LastModifiedTimeBefore"] = (
            capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
                value["last_modified_time_before"]
            )
        )
    if "last_modified_time_after" in value:
        import capo_sagemaker.types.timestamp

        out["LastModifiedTimeAfter"] = (
            capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
                value["last_modified_time_after"]
            )
        )
    if "status_equals" in value:
        import capo_sagemaker.types.inference_component_status

        out["StatusEquals"] = (
            capo_sagemaker.types.inference_component_status._serialize_aws_json_1_1(
                value["status_equals"]
            )
        )
    if "endpoint_name_equals" in value:
        out["EndpointNameEquals"] = value["endpoint_name_equals"]
    if "variant_name_equals" in value:
        out["VariantNameEquals"] = value["variant_name_equals"]
    return out
