"""Generated from Smithy shape ``com.amazonaws.appmonetization#PutEventRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.client_token
    import capo_appmonetization.types.event_properties
    import capo_appmonetization.types.quantity
    import capo_appmonetization.types.request_scope
    import capo_appmonetization.types.source_event_type
    import capo_appmonetization.types.timestamp
    import capo_appmonetization.types.user_id


class PutEventRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app the event belongs to."""
    client_token: NotRequired["capo_appmonetization.types.client_token.ClientToken"]
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error."""
    user_id: "capo_appmonetization.types.user_id.UserId"
    """The ID of the end user the event is attributed to. Do not include personally identifiable or otherwise sensitive data in this value."""
    event_type: "capo_appmonetization.types.source_event_type.SourceEventType"
    """The event type. Correlates with the event type of the metrics that aggregate it."""
    quantity: "capo_appmonetization.types.quantity.Quantity"
    """The amount of usage the event represents, as a non-negative decimal string (for example, "1" or "12.5")."""
    timestamp: "capo_appmonetization.types.timestamp.Timestamp"
    """The time the event occurred."""
    properties: NotRequired[
        "capo_appmonetization.types.event_properties.EventProperties"
    ]
    """The key/value properties carried on the event, usable in metric filters and grouping. When a metric sums or takes the max of a property, that property's value must be a plain non-negative decimal (up to 15 digits before the point and 6 after; no sign, exponent, spaces, or commas, for example "1200" or "12.5"), and events that break this are rejected."""
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """The environment of the app that this operation applies to: the live app or the app's isolated sandbox test environment."""


# --- restJson1 ser/de ---
def serialize_json(value: PutEventRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["userId"] = value["user_id"]
    out["eventType"] = value["event_type"]
    out["quantity"] = value["quantity"]
    import capo_appmonetization.types.timestamp

    out["timestamp"] = capo_appmonetization.types.timestamp.serialize_json(
        value["timestamp"]
    )
    if "properties" in value:
        import capo_appmonetization.types.event_properties

        out["properties"] = capo_appmonetization.types.event_properties.serialize_json(
            value["properties"]
        )
    return out


def deserialize_json(data: dict) -> PutEventRequest:
    out: PutEventRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    else:
        out["user_id"] = ""
    if data.get("eventType") is not None:
        out["event_type"] = data["eventType"]
    else:
        out["event_type"] = ""
    if data.get("quantity") is not None:
        out["quantity"] = data["quantity"]
    else:
        out["quantity"] = ""
    if data.get("timestamp") is not None:
        import capo_appmonetization.types.timestamp

        out["timestamp"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["timestamp"]
        )
    else:
        import datetime

        out["timestamp"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("properties") is not None:
        import capo_appmonetization.types.event_properties

        out["properties"] = (
            capo_appmonetization.types.event_properties.deserialize_json(
                data["properties"]
            )
        )
    if data.get("scope") is not None:
        import capo_appmonetization.types.request_scope

        out["scope"] = capo_appmonetization.types.request_scope.deserialize_json(
            data["scope"]
        )
    else:
        import typing

        out["scope"] = typing.cast(
            "capo_appmonetization.types.request_scope.RequestScope", ""
        )
    return out
