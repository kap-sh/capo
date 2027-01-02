"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#ListTagsForResourceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.next_token
    import capo_kinesis_video.types.resource_tags


class ListTagsForResourceOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_kinesis_video.types.next_token.NextToken"]
    """<p>If you specify this parameter and the result of a <code>ListTagsForResource</code> call is truncated, the response includes a token that you can use in the next request to fetch the next set of tags. </p>"""
    tags: NotRequired["capo_kinesis_video.types.resource_tags.ResourceTags"]
    """<p>A map of tag keys and values associated with the specified signaling channel.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceOutput:
    out: ListTagsForResourceOutput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Tags") is not None:
        import capo_kinesis_video.types.resource_tags

        out["tags"] = capo_kinesis_video.types.resource_tags._deserialize_json(
            data["Tags"]
        )
    return out
