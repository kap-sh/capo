"""Generated from Smithy shape ``com.amazonaws.efs#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_efs.types.tags
    import capo_efs.types.token


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_efs.types.tags.Tags"]
    """<p>An array of the tags for the specified EFS resource.</p>"""
    next_token: NotRequired["capo_efs.types.token.Token"]
    """<p> <code>NextToken</code> is present if the response payload is paginated. You can use <code>NextToken</code> in a subsequent request to fetch the next page of access point descriptions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_efs.types.tags

        out["tags"] = capo_efs.types.tags._deserialize_json(data["Tags"])
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
