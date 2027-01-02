"""Generated from Smithy shape ``com.amazonaws.lambda#ListTagsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.tags


class ListTagsResponse(TypedDict, closed=True):
    tags: NotRequired["capo_lambda.types.tags.Tags"]
    """<p>The resource's tags.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsResponse:
    out: ListTagsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_lambda.types.tags

        out["tags"] = capo_lambda.types.tags._deserialize_json(data["Tags"])
    return out
