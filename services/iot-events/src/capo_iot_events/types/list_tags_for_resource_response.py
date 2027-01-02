"""Generated from Smithy shape ``com.amazonaws.iotevents#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.tags


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_iot_events.types.tags.Tags"]
    """<p>The list of tags assigned to the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_iot_events.types.tags

        out["tags"] = capo_iot_events.types.tags._deserialize_json(data["tags"])
    return out
