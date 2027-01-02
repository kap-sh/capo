"""Generated from Smithy shape ``com.amazonaws.ram#ListSourceAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ram.types.max_results
    import capo_ram.types.resource_share_arn_list
    import capo_ram.types.resource_share_association_status
    import capo_ram.types.string


class ListSourceAssociationsRequest(TypedDict, closed=True):
    resource_share_arns: NotRequired[
        "capo_ram.types.resource_share_arn_list.ResourceShareArnList"
    ]
    """<p>The Amazon Resource Names (ARNs) of the resource shares for which you want to retrieve source associations.</p>"""
    source_id: NotRequired["capo_ram.types.string.String"]
    """<p>The identifier of the source for which you want to retrieve associations. This can be an account ID, Amazon Resource Name (ARN), organization ID, or organization path.</p>"""
    source_type: NotRequired["capo_ram.types.string.String"]
    """<p>The type of source for which you want to retrieve associations.</p>"""
    association_status: NotRequired[
        "capo_ram.types.resource_share_association_status.ResourceShareAssociationStatus"
    ]
    """<p>The status of the source associations that you want to retrieve.</p>"""
    next_token: NotRequired["capo_ram.types.string.String"]
    """<p>The pagination token that indicates the next set of results to retrieve.</p>"""
    max_results: NotRequired["capo_ram.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListSourceAssociationsRequest) -> dict:
    out: dict = {}
    if "resource_share_arns" in value:
        import capo_ram.types.resource_share_arn_list

        out["resourceShareArns"] = (
            capo_ram.types.resource_share_arn_list._serialize_json(
                value["resource_share_arns"]
            )
        )
    if "source_id" in value:
        out["sourceId"] = value["source_id"]
    if "source_type" in value:
        out["sourceType"] = value["source_type"]
    if "association_status" in value:
        import capo_ram.types.resource_share_association_status

        out["associationStatus"] = (
            capo_ram.types.resource_share_association_status._serialize_json(
                value["association_status"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
