"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#IntelligenceNotificationTargetEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatchomni.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.intelligence_notification_filter
    import capo_cloudwatchomni.types.intelligence_notification_target


class IntelligenceNotificationTargetEntry(TypedDict, closed=True):
    target_id: NotRequired["str"]
    """The identifier the service assigns to the entry when it is first saved. Omit it on a new entry. To keep an existing entry, echo its targetId and its target unchanged; its filter may change. An entry whose targetId is not stored on the configuration, or whose target differs from the stored target for that targetId, is rejected."""
    target: "capo_cloudwatchomni.types.intelligence_notification_target.IntelligenceNotificationTarget"
    """The destination."""
    filter: NotRequired[
        "capo_cloudwatchomni.types.intelligence_notification_filter.IntelligenceNotificationFilter"
    ]
    """The routing filter that selects which notifications reach this target. Optional. The filter sent with an entry replaces the stored one, and an entry sent without filter has no filter, so to keep an existing entry's filter, send it back with the entry. Unlike target, the filter of an existing entry may change, and a change to it is a change to notificationTargets."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IntelligenceNotificationTargetEntry) -> dict:
    out: dict = {}
    if "target_id" in value:
        out["targetId"] = value["target_id"]
    import capo_cloudwatchomni.types.intelligence_notification_target

    out["target"] = (
        capo_cloudwatchomni.types.intelligence_notification_target._serialize_cbor(
            value["target"]
        )
    )
    if "filter" in value:
        import capo_cloudwatchomni.types.intelligence_notification_filter

        out["filter"] = (
            capo_cloudwatchomni.types.intelligence_notification_filter._serialize_cbor(
                value["filter"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> IntelligenceNotificationTargetEntry:
    out: IntelligenceNotificationTargetEntry = {}  # type: ignore[typeddict-item]
    if data.get("targetId") is not None:
        out["target_id"] = data["targetId"]
    if data.get("target") is not None:
        import capo_cloudwatchomni.types.intelligence_notification_target

        out["target"] = (
            capo_cloudwatchomni.types.intelligence_notification_target._deserialize_cbor(
                data["target"]
            )
        )
    else:
        raise DeserializationError(
            "IntelligenceNotificationTargetEntry.target required"
        )
    if data.get("filter") is not None:
        import capo_cloudwatchomni.types.intelligence_notification_filter

        out["filter"] = (
            capo_cloudwatchomni.types.intelligence_notification_filter._deserialize_cbor(
                data["filter"]
            )
        )
    return out
