"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#IntelligenceNotificationFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.intelligence_notification_service_name_list
    import capo_cloudwatchomni.types.observation_severity


class IntelligenceNotificationFilter(TypedDict, closed=True):
    services: NotRequired[
        "capo_cloudwatchomni.types.intelligence_notification_service_name_list.IntelligenceNotificationServiceNameList"
    ]
    """The services whose observations reach this target. The observation reaches the target when any of its affected service names equals a listed name, ignoring case. An observation can name several services, and one match is enough. An observation with no affected services matches no list. Empty or absent means all services. Each name is 1 to 256 characters with no leading or trailing whitespace, and two names that differ only in case are rejected as duplicates. Names are stored as given and are not checked against the account's services."""
    minimum_severity: NotRequired[
        "capo_cloudwatchomni.types.observation_severity.ObservationSeverity"
    ]
    """The lowest severity that reaches this target. The observation reaches the target when its severity, ranked LOW below MEDIUM below HIGH, is at or above this value. Absent means all severities. LOW has the same effect as absent."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IntelligenceNotificationFilter) -> dict:
    out: dict = {}
    if "services" in value:
        import capo_cloudwatchomni.types.intelligence_notification_service_name_list

        out["services"] = (
            capo_cloudwatchomni.types.intelligence_notification_service_name_list._serialize_cbor(
                value["services"]
            )
        )
    if "minimum_severity" in value:
        import capo_cloudwatchomni.types.observation_severity

        out["minimumSeverity"] = (
            capo_cloudwatchomni.types.observation_severity._serialize_cbor(
                value["minimum_severity"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> IntelligenceNotificationFilter:
    out: IntelligenceNotificationFilter = {}  # type: ignore[typeddict-item]
    if data.get("services") is not None:
        import capo_cloudwatchomni.types.intelligence_notification_service_name_list

        out["services"] = (
            capo_cloudwatchomni.types.intelligence_notification_service_name_list._deserialize_cbor(
                data["services"]
            )
        )
    if data.get("minimumSeverity") is not None:
        import capo_cloudwatchomni.types.observation_severity

        out["minimum_severity"] = (
            capo_cloudwatchomni.types.observation_severity._deserialize_cbor(
                data["minimumSeverity"]
            )
        )
    return out
