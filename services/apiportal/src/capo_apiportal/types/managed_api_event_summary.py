"""Generated from Smithy shape ``com.amazonaws.apiportal#ManagedApiEventSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_apiportal.types.event_id
    import capo_apiportal.types.event_status
    import capo_apiportal.types.event_type
    import capo_apiportal.types.waf_api_security_event_detail


class ManagedApiEventSummary(TypedDict, closed=True):
    event_id: "capo_apiportal.types.event_id.EventId"
    """Event identifier; row identity and input to GetManagedApiEvent."""
    event_type: NotRequired["capo_apiportal.types.event_type.EventType"]
    """Always WAF_API_SECURITY today."""
    status: NotRequired["capo_apiportal.types.event_status.EventStatus"]
    waf_api_security_event_detail: NotRequired[
        "capo_apiportal.types.waf_api_security_event_detail.WafApiSecurityEventDetail"
    ]
    """Detail specific to a WAF API-security event; populated when eventType is WAF_API_SECURITY."""
    started_at: NotRequired["datetime.datetime"]
    """When the event was first observed."""
    ended_at: NotRequired["datetime.datetime"]
    """When the event completed; absent while it is still in progress."""
    updated_at: NotRequired["datetime.datetime"]
    """When the event was last updated."""


# --- restJson1 ser/de ---
def serialize_json(value: ManagedApiEventSummary) -> dict:
    out: dict = {}
    out["eventId"] = value["event_id"]
    if "event_type" in value:
        import capo_apiportal.types.event_type

        out["eventType"] = capo_apiportal.types.event_type.serialize_json(
            value["event_type"]
        )
    if "status" in value:
        import capo_apiportal.types.event_status

        out["status"] = capo_apiportal.types.event_status.serialize_json(
            value["status"]
        )
    if "waf_api_security_event_detail" in value:
        import capo_apiportal.types.waf_api_security_event_detail

        out["wafApiSecurityEventDetail"] = (
            capo_apiportal.types.waf_api_security_event_detail.serialize_json(
                value["waf_api_security_event_detail"]
            )
        )
    if "started_at" in value:
        import capo_apiportal.types._prelude.timestamp

        out["startedAt"] = capo_apiportal.types._prelude.timestamp.serialize_json(
            value["started_at"]
        )
    if "ended_at" in value:
        import capo_apiportal.types._prelude.timestamp

        out["endedAt"] = capo_apiportal.types._prelude.timestamp.serialize_json(
            value["ended_at"]
        )
    if "updated_at" in value:
        import capo_apiportal.types._prelude.timestamp

        out["updatedAt"] = capo_apiportal.types._prelude.timestamp.serialize_json(
            value["updated_at"]
        )
    return out


def deserialize_json(data: dict) -> ManagedApiEventSummary:
    out: ManagedApiEventSummary = {}  # type: ignore[typeddict-item]
    if data.get("eventId") is not None:
        out["event_id"] = data["eventId"]
    else:
        out["event_id"] = ""
    if data.get("eventType") is not None:
        import capo_apiportal.types.event_type

        out["event_type"] = capo_apiportal.types.event_type.deserialize_json(
            data["eventType"]
        )
    if data.get("status") is not None:
        import capo_apiportal.types.event_status

        out["status"] = capo_apiportal.types.event_status.deserialize_json(
            data["status"]
        )
    if data.get("wafApiSecurityEventDetail") is not None:
        import capo_apiportal.types.waf_api_security_event_detail

        out["waf_api_security_event_detail"] = (
            capo_apiportal.types.waf_api_security_event_detail.deserialize_json(
                data["wafApiSecurityEventDetail"]
            )
        )
    if data.get("startedAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["started_at"] = capo_apiportal.types._prelude.timestamp.deserialize_json(
            data["startedAt"]
        )
    if data.get("endedAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["ended_at"] = capo_apiportal.types._prelude.timestamp.deserialize_json(
            data["endedAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["updated_at"] = capo_apiportal.types._prelude.timestamp.deserialize_json(
            data["updatedAt"]
        )
    return out
