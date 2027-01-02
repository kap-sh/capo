"""Generated from Smithy shape ``com.amazonaws.devopsagent#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.tags


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: "capo_devops_agent.types.tags.Tags"
    """<p>Tags associated with the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_devops_agent.types.tags

        out["tags"] = capo_devops_agent.types.tags._deserialize_json(data["tags"])
    else:
        out["tags"] = {}
    return out
