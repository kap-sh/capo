"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#UpdateNotificationConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.notification_configuration
    import capo_kinesis_video.types.resource_arn
    import capo_kinesis_video.types.stream_name


class UpdateNotificationConfigurationInput(TypedDict, closed=True):
    stream_name: NotRequired["capo_kinesis_video.types.stream_name.StreamName"]
    """<p>The name of the stream from which to update the notification configuration. You must specify either the <code>StreamName</code> or the <code>StreamARN</code>.</p>"""
    stream_arn: NotRequired["capo_kinesis_video.types.resource_arn.ResourceARN"]
    """<p>The Amazon Resource Name (ARN) of the Kinesis video stream from where you want to update the notification configuration. You must specify either the <code>StreamName</code> or the <code>StreamARN</code>.</p>"""
    notification_configuration: NotRequired[
        "capo_kinesis_video.types.notification_configuration.NotificationConfiguration"
    ]
    """<p>The structure containing the information required for notifications. If the structure is null, the configuration will be deleted from the stream.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateNotificationConfigurationInput) -> dict:
    out: dict = {}
    if "stream_name" in value:
        out["StreamName"] = value["stream_name"]
    if "stream_arn" in value:
        out["StreamARN"] = value["stream_arn"]
    if "notification_configuration" in value:
        import capo_kinesis_video.types.notification_configuration

        out["NotificationConfiguration"] = (
            capo_kinesis_video.types.notification_configuration._serialize_json(
                value["notification_configuration"]
            )
        )
    return out
