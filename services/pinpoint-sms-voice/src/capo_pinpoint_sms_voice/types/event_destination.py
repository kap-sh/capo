"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoice#EventDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice.types.boolean
    import capo_pinpoint_sms_voice.types.cloud_watch_logs_destination
    import capo_pinpoint_sms_voice.types.event_types
    import capo_pinpoint_sms_voice.types.kinesis_firehose_destination
    import capo_pinpoint_sms_voice.types.sns_destination
    import capo_pinpoint_sms_voice.types.string


class EventDestination(TypedDict, closed=True):
    cloud_watch_logs_destination: NotRequired[
        "capo_pinpoint_sms_voice.types.cloud_watch_logs_destination.CloudWatchLogsDestination"
    ]
    enabled: NotRequired["capo_pinpoint_sms_voice.types.boolean.Boolean"]
    """Indicates whether or not the event destination is enabled. If the event destination is enabled, then Amazon Pinpoint sends response data to the specified event destination."""
    kinesis_firehose_destination: NotRequired[
        "capo_pinpoint_sms_voice.types.kinesis_firehose_destination.KinesisFirehoseDestination"
    ]
    matching_event_types: NotRequired[
        "capo_pinpoint_sms_voice.types.event_types.EventTypes"
    ]
    name: NotRequired["capo_pinpoint_sms_voice.types.string.String"]
    """A name that identifies the event destination configuration."""
    sns_destination: NotRequired[
        "capo_pinpoint_sms_voice.types.sns_destination.SnsDestination"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EventDestination:
    out: EventDestination = {}  # type: ignore[typeddict-item]
    if data.get("CloudWatchLogsDestination") is not None:
        import capo_pinpoint_sms_voice.types.cloud_watch_logs_destination

        out["cloud_watch_logs_destination"] = (
            capo_pinpoint_sms_voice.types.cloud_watch_logs_destination._deserialize_json(
                data["CloudWatchLogsDestination"]
            )
        )
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("KinesisFirehoseDestination") is not None:
        import capo_pinpoint_sms_voice.types.kinesis_firehose_destination

        out["kinesis_firehose_destination"] = (
            capo_pinpoint_sms_voice.types.kinesis_firehose_destination._deserialize_json(
                data["KinesisFirehoseDestination"]
            )
        )
    if data.get("MatchingEventTypes") is not None:
        import capo_pinpoint_sms_voice.types.event_types

        out["matching_event_types"] = (
            capo_pinpoint_sms_voice.types.event_types._deserialize_json(
                data["MatchingEventTypes"]
            )
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("SnsDestination") is not None:
        import capo_pinpoint_sms_voice.types.sns_destination

        out["sns_destination"] = (
            capo_pinpoint_sms_voice.types.sns_destination._deserialize_json(
                data["SnsDestination"]
            )
        )
    return out
