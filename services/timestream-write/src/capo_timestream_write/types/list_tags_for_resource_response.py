"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_write.types.tag_list


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_timestream_write.types.tag_list.TagList"]
    """<p> The tags currently associated with the Timestream resource. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_timestream_write.types.tag_list

        out["tags"] = capo_timestream_write.types.tag_list._deserialize_aws_json_1_0(
            data["Tags"]
        )
    return out
