"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.tag_list


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_chime_sdk_messaging.types.tag_list.TagList"]
    """<p>The tag key-value pairs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_chime_sdk_messaging.types.tag_list

        out["tags"] = capo_chime_sdk_messaging.types.tag_list._deserialize_json(
            data["Tags"]
        )
    return out


def _redact_sensitive(value: ListTagsForResourceResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        import capo_chime_sdk_messaging.types.tag_list

        out["tags"] = capo_chime_sdk_messaging.types.tag_list._redact_sensitive(
            value["tags"]
        )
    return out
