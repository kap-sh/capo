"""Generated from Smithy shape ``com.amazonaws.sesv2#RecommendationEvent``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.recommendation_event_description
    import capo_sesv2.types.recommendation_event_id
    import capo_sesv2.types.recommendation_event_metadata
    import capo_sesv2.types.recommendation_event_type
    import capo_sesv2.types.timestamp


class RecommendationEvent(TypedDict, closed=True):
    event_id: "capo_sesv2.types.recommendation_event_id.RecommendationEventId"
    """<p>The ID of the event.</p>"""
    type: "capo_sesv2.types.recommendation_event_type.RecommendationEventType"
    """<p>The type of the event: <code>EVIDENCE</code>, <code>ACTION</code>, or <code>OUTCOME</code>.</p>"""
    timestamp: "capo_sesv2.types.timestamp.Timestamp"
    """<p>The time when the event occurred.</p>"""
    description: "capo_sesv2.types.recommendation_event_description.RecommendationEventDescription"
    """<p>A sentence that describes the event.</p>"""
    metadata: NotRequired[
        "capo_sesv2.types.recommendation_event_metadata.RecommendationEventMetadata"
    ]
    """<p>Data about the event that depends on the recommendation type, such as the email addresses or message IDs in the evidence. Each name has one or more values.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecommendationEvent:
    out: RecommendationEvent = {}  # type: ignore[typeddict-item]
    if data.get("EventId") is not None:
        out["event_id"] = data["EventId"]
    else:
        out["event_id"] = ""
    if data.get("Type") is not None:
        import capo_sesv2.types.recommendation_event_type

        out["type"] = capo_sesv2.types.recommendation_event_type._deserialize_json(
            data["Type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_sesv2.types.recommendation_event_type.RecommendationEventType", ""
        )
    if data.get("Timestamp") is not None:
        import capo_sesv2.types.timestamp

        out["timestamp"] = capo_sesv2.types.timestamp._deserialize_json(
            data["Timestamp"]
        )
    else:
        import datetime

        out["timestamp"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    else:
        out["description"] = ""
    if data.get("Metadata") is not None:
        import capo_sesv2.types.recommendation_event_metadata

        out["metadata"] = (
            capo_sesv2.types.recommendation_event_metadata._deserialize_json(
                data["Metadata"]
            )
        )
    return out


def _redact_sensitive(value: RecommendationEvent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "metadata" in value:
        import capo_sesv2.types.recommendation_event_metadata

        out["metadata"] = (
            capo_sesv2.types.recommendation_event_metadata._redact_sensitive(
                value["metadata"]
            )
        )
    return out
