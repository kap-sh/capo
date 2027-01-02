"""Generated from Smithy shape ``com.amazonaws.dynamodb#ListTagsOfResourceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.next_token_string
    import capo_dynamodb.types.tag_list


class ListTagsOfResourceOutput(TypedDict, closed=True):
    tags: NotRequired["capo_dynamodb.types.tag_list.TagList"]
    """<p>The tags currently associated with the Amazon DynamoDB resource.</p>"""
    next_token: NotRequired["capo_dynamodb.types.next_token_string.NextTokenString"]
    """<p>If this value is returned, there are additional results to be displayed. To retrieve them, call ListTagsOfResource again, with NextToken set to this value.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListTagsOfResourceOutput:
    out: ListTagsOfResourceOutput = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_dynamodb.types.tag_list

        out["tags"] = capo_dynamodb.types.tag_list._deserialize_aws_json_1_0(
            data["Tags"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
