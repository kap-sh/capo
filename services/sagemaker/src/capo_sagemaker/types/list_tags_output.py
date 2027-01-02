"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListTagsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.tag_list


class ListTagsOutput(TypedDict, closed=True):
    tags: NotRequired["capo_sagemaker.types.tag_list.TagList"]
    """<p>An array of <code>Tag</code> objects, each with a tag key and a value.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p> If response is truncated, SageMaker includes a token in the response. You can use this token in your subsequent request to fetch next set of tokens. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsOutput:
    out: ListTagsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_sagemaker.types.tag_list

        out["tags"] = capo_sagemaker.types.tag_list._deserialize_aws_json_1_1(
            data["Tags"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
