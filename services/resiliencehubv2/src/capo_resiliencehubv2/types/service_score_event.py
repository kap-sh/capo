"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ServiceScoreEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.score_band
    import capo_resiliencehubv2.types.service_score_event_details
    import capo_resiliencehubv2.types.service_score_event_type
    import capo_resiliencehubv2.types.uuid


class ServiceScoreEvent(TypedDict, closed=True):
    event_id: "capo_resiliencehubv2.types.uuid.Uuid"
    """<p>The unique identifier of the event.</p>"""
    timestamp: "datetime.datetime"
    """<p>The timestamp of the event.</p>"""
    service_arn: "capo_resiliencehubv2.types.arn.Arn"
    """<p>The ARN of the service the event belongs to.</p>"""
    event_type: (
        "capo_resiliencehubv2.types.service_score_event_type.ServiceScoreEventType"
    )
    """<p>The type of the event.</p>"""
    old_score: NotRequired["float"]
    """<p>The score of the service before the change.</p>"""
    new_score: NotRequired["float"]
    """<p>The score of the service after the change.</p>"""
    band: NotRequired["capo_resiliencehubv2.types.score_band.ScoreBand"]
    """<p>The band of the score after the change.</p>"""
    event_details: NotRequired[
        "capo_resiliencehubv2.types.service_score_event_details.ServiceScoreEventDetails"
    ]
    """<p>The title and description of the event.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceScoreEvent:
    out: ServiceScoreEvent = {}  # type: ignore[typeddict-item]
    if data.get("eventId") is not None:
        out["event_id"] = data["eventId"]
    else:
        out["event_id"] = ""
    if data.get("timestamp") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["timestamp"] = (
            capo_resiliencehubv2.types._prelude.timestamp._deserialize_json(
                data["timestamp"]
            )
        )
    else:
        import datetime

        out["timestamp"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    else:
        out["service_arn"] = ""
    if data.get("eventType") is not None:
        import capo_resiliencehubv2.types.service_score_event_type

        out["event_type"] = (
            capo_resiliencehubv2.types.service_score_event_type._deserialize_json(
                data["eventType"]
            )
        )
    else:
        import typing

        out["event_type"] = typing.cast(
            "capo_resiliencehubv2.types.service_score_event_type.ServiceScoreEventType",
            "",
        )
    if data.get("oldScore") is not None:
        out["old_score"] = float(data["oldScore"])
    if data.get("newScore") is not None:
        out["new_score"] = float(data["newScore"])
    if data.get("band") is not None:
        import capo_resiliencehubv2.types.score_band

        out["band"] = capo_resiliencehubv2.types.score_band._deserialize_json(
            data["band"]
        )
    if data.get("eventDetails") is not None:
        import capo_resiliencehubv2.types.service_score_event_details

        out["event_details"] = (
            capo_resiliencehubv2.types.service_score_event_details._deserialize_json(
                data["eventDetails"]
            )
        )
    return out
