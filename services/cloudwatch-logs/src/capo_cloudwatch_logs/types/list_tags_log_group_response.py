"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#ListTagsLogGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.tags


class ListTagsLogGroupResponse(TypedDict, closed=True):
    tags: NotRequired["capo_cloudwatch_logs.types.tags.Tags"]
    """<p>The tags for the log group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsLogGroupResponse:
    out: ListTagsLogGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_cloudwatch_logs.types.tags

        out["tags"] = capo_cloudwatch_logs.types.tags._deserialize_aws_json_1_1(
            data["tags"]
        )
    return out
