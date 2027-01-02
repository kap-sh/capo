"""Generated from Smithy shape ``com.amazonaws.appmesh#ListTagsForResourceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.tag_list


class ListTagsForResourceOutput(TypedDict, closed=True):
    tags: "capo_app_mesh.types.tag_list.TagList"
    """<p>The tags for the resource.</p>"""
    next_token: NotRequired["str"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListTagsForResource</code> request. When the results of a <code>ListTagsForResource</code> request exceed <code>limit</code>, you can use this value to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceOutput:
    out: ListTagsForResourceOutput = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_app_mesh.types.tag_list

        out["tags"] = capo_app_mesh.types.tag_list._deserialize_json(data["tags"])
    else:
        out["tags"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
