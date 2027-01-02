"""Generated from Smithy shape ``com.amazonaws.timestreaminfluxdb#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_influxdb.types.response_tag_map


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_timestream_influxdb.types.response_tag_map.ResponseTagMap"]
    """<p>A list of tags used to categorize and track resources.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_timestream_influxdb.types.response_tag_map

        out["tags"] = (
            capo_timestream_influxdb.types.response_tag_map._deserialize_aws_json_1_0(
                data["tags"]
            )
        )
    return out
