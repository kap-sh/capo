"""Generated from Smithy shape ``com.amazonaws.kafka#ListTopicReassignmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of_topic_reassignment_info
    import capo_kafka.types.__string


class ListTopicReassignmentsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_kafka.types.__string.__string"]
    """<p>If the response is truncated, it returns a nextToken. Send this in the subsequent request to get the remaining results.</p>"""
    reassignments: NotRequired[
        "capo_kafka.types.__list_of_topic_reassignment_info.__listOfTopicReassignmentInfo"
    ]
    """<p>A list of topic reassignment operation summaries.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListTopicReassignmentsResponse) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "reassignments" in value:
        import capo_kafka.types.__list_of_topic_reassignment_info

        out["reassignments"] = (
            capo_kafka.types.__list_of_topic_reassignment_info.serialize_json(
                value["reassignments"]
            )
        )
    return out


def deserialize_json(data: dict) -> ListTopicReassignmentsResponse:
    out: ListTopicReassignmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("reassignments") is not None:
        import capo_kafka.types.__list_of_topic_reassignment_info

        out["reassignments"] = (
            capo_kafka.types.__list_of_topic_reassignment_info.deserialize_json(
                data["reassignments"]
            )
        )
    return out
