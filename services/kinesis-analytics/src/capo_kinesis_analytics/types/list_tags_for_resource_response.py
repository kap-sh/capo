"""Generated from Smithy shape ``com.amazonaws.kinesisanalytics#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics.types.tags


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_kinesis_analytics.types.tags.Tags"]
    """<p>The key-value tags assigned to the application.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_kinesis_analytics.types.tags

        out["tags"] = capo_kinesis_analytics.types.tags._deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out
