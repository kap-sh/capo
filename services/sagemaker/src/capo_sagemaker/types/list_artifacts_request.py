"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListArtifactsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.sort_artifacts_by
    import capo_sagemaker.types.sort_order
    import capo_sagemaker.types.source_uri
    import capo_sagemaker.types.string256
    import capo_sagemaker.types.timestamp


class ListArtifactsRequest(TypedDict, closed=True):
    source_uri: NotRequired["capo_sagemaker.types.source_uri.SourceUri"]
    """<p>A filter that returns only artifacts with the specified source URI.</p>"""
    artifact_type: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>A filter that returns only artifacts of the specified type.</p>"""
    created_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter that returns only artifacts created on or after the specified time.</p>"""
    created_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter that returns only artifacts created on or before the specified time.</p>"""
    sort_by: NotRequired["capo_sagemaker.types.sort_artifacts_by.SortArtifactsBy"]
    """<p>The property used to sort results. The default value is <code>CreationTime</code>.</p>"""
    sort_order: NotRequired["capo_sagemaker.types.sort_order.SortOrder"]
    """<p>The sort order. The default value is <code>Descending</code>.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous call to <code>ListArtifacts</code> didn't return the full set of artifacts, the call returns a token for getting the next set of artifacts.</p>"""
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The maximum number of artifacts to return in the response. The default value is 10.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListArtifactsRequest) -> dict:
    out: dict = {}
    if "source_uri" in value:
        out["SourceUri"] = value["source_uri"]
    if "artifact_type" in value:
        out["ArtifactType"] = value["artifact_type"]
    if "created_after" in value:
        import capo_sagemaker.types.timestamp

        out["CreatedAfter"] = capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
            value["created_after"]
        )
    if "created_before" in value:
        import capo_sagemaker.types.timestamp

        out["CreatedBefore"] = capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
            value["created_before"]
        )
    if "sort_by" in value:
        import capo_sagemaker.types.sort_artifacts_by

        out["SortBy"] = capo_sagemaker.types.sort_artifacts_by._serialize_aws_json_1_1(
            value["sort_by"]
        )
    if "sort_order" in value:
        import capo_sagemaker.types.sort_order

        out["SortOrder"] = capo_sagemaker.types.sort_order._serialize_aws_json_1_1(
            value["sort_order"]
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
