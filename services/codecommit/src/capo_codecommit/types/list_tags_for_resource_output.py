"""Generated from Smithy shape ``com.amazonaws.codecommit#ListTagsForResourceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.next_token
    import capo_codecommit.types.tags_map


class ListTagsForResourceOutput(TypedDict, closed=True):
    tags: NotRequired["capo_codecommit.types.tags_map.TagsMap"]
    """<p>A list of tag key and value pairs associated with the specified resource.</p>"""
    next_token: NotRequired["capo_codecommit.types.next_token.NextToken"]
    """<p>An enumeration token that allows the operation to batch the next results of the operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsForResourceOutput:
    out: ListTagsForResourceOutput = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_codecommit.types.tags_map

        out["tags"] = capo_codecommit.types.tags_map._deserialize_aws_json_1_1(
            data["tags"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
