"""Generated from Smithy shape ``com.amazonaws.storagegateway#DescribeSnapshotScheduleOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.description
    import capo_storage_gateway.types.gateway_timezone
    import capo_storage_gateway.types.hour_of_day
    import capo_storage_gateway.types.recurrence_in_hours
    import capo_storage_gateway.types.tags
    import capo_storage_gateway.types.volume_arn


class DescribeSnapshotScheduleOutput(TypedDict, closed=True):
    volume_arn: NotRequired["capo_storage_gateway.types.volume_arn.VolumeARN"]
    """<p>The Amazon Resource Name (ARN) of the volume that was specified in the request.</p>"""
    start_at: NotRequired["capo_storage_gateway.types.hour_of_day.HourOfDay"]
    """<p>The hour of the day at which the snapshot schedule begins represented as <i>hh</i>, where <i>hh</i> is the hour (0 to 23). The hour of the day is in the time zone of the gateway.</p>"""
    recurrence_in_hours: NotRequired[
        "capo_storage_gateway.types.recurrence_in_hours.RecurrenceInHours"
    ]
    """<p>The number of hours between snapshots.</p>"""
    description: NotRequired["capo_storage_gateway.types.description.Description"]
    """<p>The snapshot description.</p>"""
    timezone: NotRequired["capo_storage_gateway.types.gateway_timezone.GatewayTimezone"]
    """<p>A value that indicates the time zone of the gateway.</p>"""
    tags: NotRequired["capo_storage_gateway.types.tags.Tags"]
    """<p>A list of up to 50 tags assigned to the snapshot schedule, sorted alphabetically by key name. Each tag is a key-value pair. For a gateway with more than 10 tags assigned, you can view all tags using the <code>ListTagsForResource</code> API operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeSnapshotScheduleOutput:
    out: DescribeSnapshotScheduleOutput = {}  # type: ignore[typeddict-item]
    if data.get("VolumeARN") is not None:
        out["volume_arn"] = data["VolumeARN"]
    if data.get("StartAt") is not None:
        out["start_at"] = data["StartAt"]
    if data.get("RecurrenceInHours") is not None:
        out["recurrence_in_hours"] = data["RecurrenceInHours"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Timezone") is not None:
        out["timezone"] = data["Timezone"]
    if data.get("Tags") is not None:
        import capo_storage_gateway.types.tags

        out["tags"] = capo_storage_gateway.types.tags._deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out
