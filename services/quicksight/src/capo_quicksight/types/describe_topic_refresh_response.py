"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeTopicRefreshResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string
    import capo_quicksight.types.topic_refresh_details


class DescribeTopicRefreshResponse(TypedDict, closed=True):
    refresh_details: NotRequired[
        "capo_quicksight.types.topic_refresh_details.TopicRefreshDetails"
    ]
    """<p>Details of the refresh, which is performed when the topic is created or updated.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeTopicRefreshResponse:
    out: DescribeTopicRefreshResponse = {}  # type: ignore[typeddict-item]
    if data.get("RefreshDetails") is not None:
        import capo_quicksight.types.topic_refresh_details

        out["refresh_details"] = (
            capo_quicksight.types.topic_refresh_details._deserialize_json(
                data["RefreshDetails"]
            )
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
