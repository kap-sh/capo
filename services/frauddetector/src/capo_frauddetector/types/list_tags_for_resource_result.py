"""Generated from Smithy shape ``com.amazonaws.frauddetector#ListTagsForResourceResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.string
    import capo_frauddetector.types.tag_list


class ListTagsForResourceResult(TypedDict, closed=True):
    tags: NotRequired["capo_frauddetector.types.tag_list.tagList"]
    """<p>A collection of key and value pairs.</p>"""
    next_token: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The next token for subsequent requests. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsForResourceResult:
    out: ListTagsForResourceResult = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_frauddetector.types.tag_list

        out["tags"] = capo_frauddetector.types.tag_list._deserialize_aws_json_1_1(
            data["tags"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
