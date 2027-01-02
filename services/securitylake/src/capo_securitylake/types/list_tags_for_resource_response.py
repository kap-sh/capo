"""Generated from Smithy shape ``com.amazonaws.securitylake#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.tag_list


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_securitylake.types.tag_list.TagList"]
    """<p>An array of objects, one for each tag (key and value) that’s associated with the Amazon Security Lake resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_securitylake.types.tag_list

        out["tags"] = capo_securitylake.types.tag_list._deserialize_json(data["tags"])
    return out
