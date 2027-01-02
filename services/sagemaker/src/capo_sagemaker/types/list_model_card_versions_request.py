"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListModelCardVersionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.model_card_name_or_arn
    import capo_sagemaker.types.model_card_sort_order
    import capo_sagemaker.types.model_card_status
    import capo_sagemaker.types.model_card_version_sort_by
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.timestamp


class ListModelCardVersionsRequest(TypedDict, closed=True):
    creation_time_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Only list model card versions that were created after the time specified.</p>"""
    creation_time_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Only list model card versions that were created before the time specified.</p>"""
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The maximum number of model card versions to list.</p>"""
    model_card_name: NotRequired[
        "capo_sagemaker.types.model_card_name_or_arn.ModelCardNameOrArn"
    ]
    """<p>List model card versions for the model card with the specified name or Amazon Resource Name (ARN).</p>"""
    model_card_status: NotRequired[
        "capo_sagemaker.types.model_card_status.ModelCardStatus"
    ]
    """<p>Only list model card versions with the specified approval status.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response to a previous <code>ListModelCardVersions</code> request was truncated, the response includes a <code>NextToken</code>. To retrieve the next set of model card versions, use the token in the next request.</p>"""
    sort_by: NotRequired[
        "capo_sagemaker.types.model_card_version_sort_by.ModelCardVersionSortBy"
    ]
    """<p>Sort listed model card versions by version. Sorts by version by default.</p>"""
    sort_order: NotRequired[
        "capo_sagemaker.types.model_card_sort_order.ModelCardSortOrder"
    ]
    """<p>Sort model card versions by ascending or descending order.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListModelCardVersionsRequest) -> dict:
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
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "model_card_name" in value:
        out["ModelCardName"] = value["model_card_name"]
    if "model_card_status" in value:
        import capo_sagemaker.types.model_card_status

        out["ModelCardStatus"] = (
            capo_sagemaker.types.model_card_status._serialize_aws_json_1_1(
                value["model_card_status"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "sort_by" in value:
        import capo_sagemaker.types.model_card_version_sort_by

        out["SortBy"] = (
            capo_sagemaker.types.model_card_version_sort_by._serialize_aws_json_1_1(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_sagemaker.types.model_card_sort_order

        out["SortOrder"] = (
            capo_sagemaker.types.model_card_sort_order._serialize_aws_json_1_1(
                value["sort_order"]
            )
        )
    return out
