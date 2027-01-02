"""Generated from Smithy shape ``com.amazonaws.socialmessaging#ListTagsForResourceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.tag_list


class ListTagsForResourceOutput(TypedDict, closed=True):
    status_code: NotRequired["int"]
    """<p>The status code of the response.</p>"""
    tags: NotRequired["capo_socialmessaging.types.tag_list.TagList"]
    """<p>The tags for the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceOutput:
    out: ListTagsForResourceOutput = {}  # type: ignore[typeddict-item]
    if data.get("statusCode") is not None:
        out["status_code"] = data["statusCode"]
    if data.get("tags") is not None:
        import capo_socialmessaging.types.tag_list

        out["tags"] = capo_socialmessaging.types.tag_list._deserialize_json(
            data["tags"]
        )
    return out
