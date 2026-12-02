"""Generated from Smithy shape ``com.amazonaws.appmonetization#PutAwsServiceEventResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.service_event_status


class PutAwsServiceEventResponse(TypedDict, closed=True):
    event_id: "str"
    """The ID assigned to the recorded event."""
    status: "capo_appmonetization.types.service_event_status.ServiceEventStatus"
    """The processing status of the accepted event."""


# --- restJson1 ser/de ---
def serialize_json(value: PutAwsServiceEventResponse) -> dict:
    out: dict = {}
    out["eventId"] = value["event_id"]
    import capo_appmonetization.types.service_event_status

    out["status"] = capo_appmonetization.types.service_event_status.serialize_json(
        value["status"]
    )
    return out


def deserialize_json(data: dict) -> PutAwsServiceEventResponse:
    out: PutAwsServiceEventResponse = {}  # type: ignore[typeddict-item]
    if data.get("eventId") is not None:
        out["event_id"] = data["eventId"]
    else:
        out["event_id"] = ""
    if data.get("status") is not None:
        import capo_appmonetization.types.service_event_status

        out["status"] = (
            capo_appmonetization.types.service_event_status.deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_appmonetization.types.service_event_status.ServiceEventStatus", ""
        )
    return out
