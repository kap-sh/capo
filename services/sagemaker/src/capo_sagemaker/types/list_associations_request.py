"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.association_edge_type
    import capo_sagemaker.types.association_entity_arn
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.sort_associations_by
    import capo_sagemaker.types.sort_order
    import capo_sagemaker.types.string256
    import capo_sagemaker.types.timestamp


class ListAssociationsRequest(TypedDict, closed=True):
    source_arn: NotRequired[
        "capo_sagemaker.types.association_entity_arn.AssociationEntityArn"
    ]
    """<p>A filter that returns only associations with the specified source ARN.</p>"""
    destination_arn: NotRequired[
        "capo_sagemaker.types.association_entity_arn.AssociationEntityArn"
    ]
    """<p>A filter that returns only associations with the specified destination Amazon Resource Name (ARN).</p>"""
    source_type: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>A filter that returns only associations with the specified source type.</p>"""
    destination_type: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>A filter that returns only associations with the specified destination type.</p>"""
    association_type: NotRequired[
        "capo_sagemaker.types.association_edge_type.AssociationEdgeType"
    ]
    """<p>A filter that returns only associations of the specified type.</p>"""
    created_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter that returns only associations created on or after the specified time.</p>"""
    created_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter that returns only associations created on or before the specified time.</p>"""
    sort_by: NotRequired["capo_sagemaker.types.sort_associations_by.SortAssociationsBy"]
    """<p>The property used to sort results. The default value is <code>CreationTime</code>.</p>"""
    sort_order: NotRequired["capo_sagemaker.types.sort_order.SortOrder"]
    """<p>The sort order. The default value is <code>Descending</code>.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous call to <code>ListAssociations</code> didn't return the full set of associations, the call returns a token for getting the next set of associations.</p>"""
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The maximum number of associations to return in the response. The default value is 10.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListAssociationsRequest) -> dict:
    out: dict = {}
    if "source_arn" in value:
        out["SourceArn"] = value["source_arn"]
    if "destination_arn" in value:
        out["DestinationArn"] = value["destination_arn"]
    if "source_type" in value:
        out["SourceType"] = value["source_type"]
    if "destination_type" in value:
        out["DestinationType"] = value["destination_type"]
    if "association_type" in value:
        import capo_sagemaker.types.association_edge_type

        out["AssociationType"] = (
            capo_sagemaker.types.association_edge_type._serialize_aws_json_1_1(
                value["association_type"]
            )
        )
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
        import capo_sagemaker.types.sort_associations_by

        out["SortBy"] = (
            capo_sagemaker.types.sort_associations_by._serialize_aws_json_1_1(
                value["sort_by"]
            )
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
