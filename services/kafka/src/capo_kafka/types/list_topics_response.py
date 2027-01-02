"""Generated from Smithy shape ``com.amazonaws.kafka#ListTopicsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of_topic_info
    import capo_kafka.types.__string


class ListTopicsResponse(TypedDict, closed=True):
    topics: NotRequired["capo_kafka.types.__list_of_topic_info.__listOfTopicInfo"]
    """<p>List containing topics info.</p>"""
    next_token: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The paginated results marker. When the result of a ListTopics operation is truncated, the call returns NextToken in the response. To get another batch of configurations, provide this token in your next request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTopicsResponse:
    out: ListTopicsResponse = {}  # type: ignore[typeddict-item]
    if data.get("topics") is not None:
        import capo_kafka.types.__list_of_topic_info

        out["topics"] = capo_kafka.types.__list_of_topic_info._deserialize_json(
            data["topics"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
