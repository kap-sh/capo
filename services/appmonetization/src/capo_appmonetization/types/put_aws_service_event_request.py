"""Generated from Smithy shape ``com.amazonaws.appmonetization#PutAwsServiceEventRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.client_token
    import capo_appmonetization.types.event_properties
    import capo_appmonetization.types.operation_name
    import capo_appmonetization.types.quantity
    import capo_appmonetization.types.region
    import capo_appmonetization.types.request_scope
    import capo_appmonetization.types.service_name
    import capo_appmonetization.types.timestamp
    import capo_appmonetization.types.user_id


class PutAwsServiceEventRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    client_token: NotRequired["capo_appmonetization.types.client_token.ClientToken"]
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error."""
    user_id: "capo_appmonetization.types.user_id.UserId"
    """An opaque identifier that you assign to an end user. Do not include personally identifiable or otherwise sensitive data in this value."""
    service: "capo_appmonetization.types.service_name.ServiceName"
    """The AWS service name that emitted the usage event."""
    operation: "capo_appmonetization.types.operation_name.OperationName"
    """The AWS operation (API action) that produced the usage event."""
    quantity: NotRequired["capo_appmonetization.types.quantity.Quantity"]
    """A non-negative decimal quantity represented as a string (for example, "1500" or "12.5")."""
    timestamp: "capo_appmonetization.types.timestamp.Timestamp"
    """The time the event occurred, as an ISO-8601 date-time in UTC (for example, "2026-07-26T15:04:05Z")."""
    aws_region: NotRequired["capo_appmonetization.types.region.Region"]
    """The AWS Region in which the event occurred."""
    properties: NotRequired[
        "capo_appmonetization.types.event_properties.EventProperties"
    ]
    """The key/value properties carried on a usage event. Property values can be referenced by metric filters and grouping."""
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """The environment of the app that this operation applies to. Specify live to use the live app, or sandbox to use the app's isolated test environment."""


# --- restJson1 ser/de ---
def serialize_json(value: PutAwsServiceEventRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["userId"] = value["user_id"]
    out["service"] = value["service"]
    out["operation"] = value["operation"]
    if "quantity" in value:
        out["quantity"] = value["quantity"]
    import capo_appmonetization.types.timestamp

    out["timestamp"] = capo_appmonetization.types.timestamp.serialize_json(
        value["timestamp"]
    )
    if "aws_region" in value:
        out["awsRegion"] = value["aws_region"]
    if "properties" in value:
        import capo_appmonetization.types.event_properties

        out["properties"] = capo_appmonetization.types.event_properties.serialize_json(
            value["properties"]
        )
    return out


def deserialize_json(data: dict) -> PutAwsServiceEventRequest:
    out: PutAwsServiceEventRequest = {}  # type: ignore[typeddict-item]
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
    if data.get("service") is not None:
        out["service"] = data["service"]
    else:
        out["service"] = ""
    if data.get("operation") is not None:
        out["operation"] = data["operation"]
    else:
        out["operation"] = ""
    if data.get("quantity") is not None:
        out["quantity"] = data["quantity"]
    if data.get("timestamp") is not None:
        import capo_appmonetization.types.timestamp

        out["timestamp"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["timestamp"]
        )
    else:
        import datetime

        out["timestamp"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("awsRegion") is not None:
        out["aws_region"] = data["awsRegion"]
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
