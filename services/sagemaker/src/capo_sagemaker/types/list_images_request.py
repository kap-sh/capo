"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListImagesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.image_name_contains
    import capo_sagemaker.types.image_sort_by
    import capo_sagemaker.types.image_sort_order
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.timestamp


class ListImagesRequest(TypedDict, closed=True):
    creation_time_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter that returns only images created on or after the specified time.</p>"""
    creation_time_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter that returns only images created on or before the specified time.</p>"""
    last_modified_time_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter that returns only images modified on or after the specified time.</p>"""
    last_modified_time_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter that returns only images modified on or before the specified time.</p>"""
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The maximum number of images to return in the response. The default value is 10. </p>"""
    name_contains: NotRequired[
        "capo_sagemaker.types.image_name_contains.ImageNameContains"
    ]
    """<p>A filter that returns only images whose name contains the specified string.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous call to <code>ListImages</code> didn't return the full set of images, the call returns a token for getting the next set of images.</p>"""
    sort_by: NotRequired["capo_sagemaker.types.image_sort_by.ImageSortBy"]
    """<p>The property used to sort results. The default value is <code>CREATION_TIME</code>.</p>"""
    sort_order: NotRequired["capo_sagemaker.types.image_sort_order.ImageSortOrder"]
    """<p>The sort order. The default value is <code>DESCENDING</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListImagesRequest) -> dict:
    out: dict = {}
    if "creation_time_after" in value:
        import capo_sagemaker.types.timestamp

        out["CreationTimeAfter"] = (
            capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
                value["creation_time_after"]
            )
        )
    if "creation_time_before" in value:
        import capo_sagemaker.types.timestamp

        out["CreationTimeBefore"] = (
            capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
                value["creation_time_before"]
            )
        )
    if "last_modified_time_after" in value:
        import capo_sagemaker.types.timestamp

        out["LastModifiedTimeAfter"] = (
            capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
                value["last_modified_time_after"]
            )
        )
    if "last_modified_time_before" in value:
        import capo_sagemaker.types.timestamp

        out["LastModifiedTimeBefore"] = (
            capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
                value["last_modified_time_before"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "name_contains" in value:
        out["NameContains"] = value["name_contains"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "sort_by" in value:
        import capo_sagemaker.types.image_sort_by

        out["SortBy"] = capo_sagemaker.types.image_sort_by._serialize_aws_json_1_1(
            value["sort_by"]
        )
    if "sort_order" in value:
        import capo_sagemaker.types.image_sort_order

        out["SortOrder"] = (
            capo_sagemaker.types.image_sort_order._serialize_aws_json_1_1(
                value["sort_order"]
            )
        )
    return out
