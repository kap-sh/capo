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
def serialize_json(value: ServiceScoreEvent) -> dict:
    out: dict = {}
    out["eventId"] = value["event_id"]
    import capo_resiliencehubv2.types._prelude.timestamp

    out["timestamp"] = capo_resiliencehubv2.types._prelude.timestamp.serialize_json(
        value["timestamp"]
    )
    out["serviceArn"] = value["service_arn"]
    import capo_resiliencehubv2.types.service_score_event_type

    out["eventType"] = (
        capo_resiliencehubv2.types.service_score_event_type.serialize_json(
            value["event_type"]
        )
    )
    if "old_score" in value:
        out["oldScore"] = (
            "NaN"
            if value["old_score"] != value["old_score"]
            else "Infinity"
            if value["old_score"] == float("inf")
            else "-Infinity"
            if value["old_score"] == float("-inf")
            else value["old_score"]
        )
    if "new_score" in value:
        out["newScore"] = (
            "NaN"
            if value["new_score"] != value["new_score"]
            else "Infinity"
            if value["new_score"] == float("inf")
            else "-Infinity"
            if value["new_score"] == float("-inf")
            else value["new_score"]
        )
    if "band" in value:
        import capo_resiliencehubv2.types.score_band

        out["band"] = capo_resiliencehubv2.types.score_band.serialize_json(
            value["band"]
        )
    if "event_details" in value:
        import capo_resiliencehubv2.types.service_score_event_details

        out["eventDetails"] = (
            capo_resiliencehubv2.types.service_score_event_details.serialize_json(
                value["event_details"]
            )
        )
    return out


def deserialize_json(data: dict) -> ServiceScoreEvent:
    out: ServiceScoreEvent = {}  # type: ignore[typeddict-item]
    if data.get("eventId") is not None:
        out["event_id"] = data["eventId"]
    else:
        out["event_id"] = ""
    if data.get("timestamp") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["timestamp"] = (
            capo_resiliencehubv2.types._prelude.timestamp.deserialize_json(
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
            capo_resiliencehubv2.types.service_score_event_type.deserialize_json(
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

        out["band"] = capo_resiliencehubv2.types.score_band.deserialize_json(
            data["band"]
        )
    if data.get("eventDetails") is not None:
        import capo_resiliencehubv2.types.service_score_event_details

        out["event_details"] = (
            capo_resiliencehubv2.types.service_score_event_details.deserialize_json(
                data["eventDetails"]
            )
        )
    return out
