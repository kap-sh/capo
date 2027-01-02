"""Generated from Smithy shape ``com.amazonaws.workspacesweb#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.tag_list


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_workspaces_web.types.tag_list.TagList"]
    """<p>The tags of the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_workspaces_web.types.tag_list

        out["tags"] = capo_workspaces_web.types.tag_list._deserialize_json(data["tags"])
    return out


def _redact_sensitive(value: ListTagsForResourceResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        import capo_workspaces_web.types.tag_list

        out["tags"] = capo_workspaces_web.types.tag_list._redact_sensitive(
            value["tags"]
        )
    return out
