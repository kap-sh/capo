"""Generated from Smithy shape ``com.amazonaws.wickr#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.network_tags


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_wickr.types.network_tags.NetworkTags"]
    """<p>The tag key-value pairs associated with the network.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListTagsForResourceResponse) -> dict:
    out: dict = {}
    if "tags" in value:
        import capo_wickr.types.network_tags

        out["tags"] = capo_wickr.types.network_tags.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_wickr.types.network_tags

        out["tags"] = capo_wickr.types.network_tags.deserialize_json(data["tags"])
    return out
