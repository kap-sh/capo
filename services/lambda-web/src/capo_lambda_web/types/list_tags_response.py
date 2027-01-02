"""Generated from Smithy shape ``com.amazonaws.lambdaweb#ListTagsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda_web.types.tags


class ListTagsResponse(TypedDict, closed=True):
    tags: NotRequired["capo_lambda_web.types.tags.Tags"]
    """<p>A map of tag keys and values associated with the web function.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsResponse:
    out: ListTagsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_lambda_web.types.tags

        out["tags"] = capo_lambda_web.types.tags._deserialize_json(data["Tags"])
    return out
