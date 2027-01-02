"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#EventDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.cloud_watch_logs_destination
    import capo_pinpoint_sms_voice_v2.types.event_destination_name
    import capo_pinpoint_sms_voice_v2.types.event_type_list
    import capo_pinpoint_sms_voice_v2.types.kinesis_firehose_destination
    import capo_pinpoint_sms_voice_v2.types.sns_destination


class EventDestination(TypedDict, closed=True):
    event_destination_name: (
        "capo_pinpoint_sms_voice_v2.types.event_destination_name.EventDestinationName"
    )
    """<p>The name of the EventDestination.</p>"""
    enabled: "bool"
    """<p>When set to true events will be logged.</p>"""
    matching_event_types: (
        "capo_pinpoint_sms_voice_v2.types.event_type_list.EventTypeList"
    )
    """<p>An array of event types that determine which events to log.</p> <note> <p>The <code>TEXT_SENT</code> event type is not supported.</p> </note>"""
    cloud_watch_logs_destination: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.cloud_watch_logs_destination.CloudWatchLogsDestination"
    ]
    """<p>An object that contains information about an event destination that sends logging events to Amazon CloudWatch logs.</p>"""
    kinesis_firehose_destination: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.kinesis_firehose_destination.KinesisFirehoseDestination"
    ]
    """<p>An object that contains information about an event destination for logging to Amazon Data Firehose.</p>"""
    sns_destination: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.sns_destination.SnsDestination"
    ]
    """<p>An object that contains information about an event destination that sends logging events to Amazon SNS.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> EventDestination:
    out: EventDestination = {}  # type: ignore[typeddict-item]
    if data.get("EventDestinationName") is not None:
        out["event_destination_name"] = data["EventDestinationName"]
    else:
        out["event_destination_name"] = ""
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    else:
        out["enabled"] = False
    if data.get("MatchingEventTypes") is not None:
        import capo_pinpoint_sms_voice_v2.types.event_type_list

        out["matching_event_types"] = (
            capo_pinpoint_sms_voice_v2.types.event_type_list._deserialize_aws_json_1_0(
                data["MatchingEventTypes"]
            )
        )
    else:
        out["matching_event_types"] = []
    if data.get("CloudWatchLogsDestination") is not None:
        import capo_pinpoint_sms_voice_v2.types.cloud_watch_logs_destination

        out["cloud_watch_logs_destination"] = (
            capo_pinpoint_sms_voice_v2.types.cloud_watch_logs_destination._deserialize_aws_json_1_0(
                data["CloudWatchLogsDestination"]
            )
        )
    if data.get("KinesisFirehoseDestination") is not None:
        import capo_pinpoint_sms_voice_v2.types.kinesis_firehose_destination

        out["kinesis_firehose_destination"] = (
            capo_pinpoint_sms_voice_v2.types.kinesis_firehose_destination._deserialize_aws_json_1_0(
                data["KinesisFirehoseDestination"]
            )
        )
    if data.get("SnsDestination") is not None:
        import capo_pinpoint_sms_voice_v2.types.sns_destination

        out["sns_destination"] = (
            capo_pinpoint_sms_voice_v2.types.sns_destination._deserialize_aws_json_1_0(
                data["SnsDestination"]
            )
        )
    return out
