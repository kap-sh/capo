"""Generated from Smithy shape ``com.amazonaws.iot#ListRelatedResourcesForAuditFindingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.next_token
    import capo_iot.types.related_resources


class ListRelatedResourcesForAuditFindingResponse(TypedDict, closed=True):
    related_resources: NotRequired["capo_iot.types.related_resources.RelatedResources"]
    """<p>The related resources.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>A token that can be used to retrieve the next set of results, or <code>null</code> for the first API call.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRelatedResourcesForAuditFindingResponse:
    out: ListRelatedResourcesForAuditFindingResponse = {}  # type: ignore[typeddict-item]
    if data.get("relatedResources") is not None:
        import capo_iot.types.related_resources

        out["related_resources"] = capo_iot.types.related_resources._deserialize_json(
            data["relatedResources"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
