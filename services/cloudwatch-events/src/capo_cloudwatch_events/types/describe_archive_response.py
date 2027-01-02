"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#DescribeArchiveResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.archive_arn
    import capo_cloudwatch_events.types.archive_description
    import capo_cloudwatch_events.types.archive_name
    import capo_cloudwatch_events.types.archive_state
    import capo_cloudwatch_events.types.archive_state_reason
    import capo_cloudwatch_events.types.arn
    import capo_cloudwatch_events.types.event_pattern
    import capo_cloudwatch_events.types.long
    import capo_cloudwatch_events.types.retention_days
    import capo_cloudwatch_events.types.timestamp


class DescribeArchiveResponse(TypedDict, closed=True):
    archive_arn: NotRequired["capo_cloudwatch_events.types.archive_arn.ArchiveArn"]
    """<p>The ARN of the archive.</p>"""
    archive_name: NotRequired["capo_cloudwatch_events.types.archive_name.ArchiveName"]
    """<p>The name of the archive.</p>"""
    event_source_arn: NotRequired["capo_cloudwatch_events.types.arn.Arn"]
    """<p>The ARN of the event source associated with the archive.</p>"""
    description: NotRequired[
        "capo_cloudwatch_events.types.archive_description.ArchiveDescription"
    ]
    """<p>The description of the archive.</p>"""
    event_pattern: NotRequired[
        "capo_cloudwatch_events.types.event_pattern.EventPattern"
    ]
    """<p>The event pattern used to filter events sent to the archive.</p>"""
    state: NotRequired["capo_cloudwatch_events.types.archive_state.ArchiveState"]
    """<p>The state of the archive.</p>"""
    state_reason: NotRequired[
        "capo_cloudwatch_events.types.archive_state_reason.ArchiveStateReason"
    ]
    """<p>The reason that the archive is in the state.</p>"""
    retention_days: NotRequired[
        "capo_cloudwatch_events.types.retention_days.RetentionDays"
    ]
    """<p>The number of days to retain events for in the archive.</p>"""
    size_bytes: "capo_cloudwatch_events.types.long.Long"
    """<p>The size of the archive in bytes.</p>"""
    event_count: "capo_cloudwatch_events.types.long.Long"
    """<p>The number of events in the archive.</p>"""
    creation_time: NotRequired["capo_cloudwatch_events.types.timestamp.Timestamp"]
    """<p>The time at which the archive was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeArchiveResponse:
    out: DescribeArchiveResponse = {}  # type: ignore[typeddict-item]
    if data.get("ArchiveArn") is not None:
        out["archive_arn"] = data["ArchiveArn"]
    if data.get("ArchiveName") is not None:
        out["archive_name"] = data["ArchiveName"]
    if data.get("EventSourceArn") is not None:
        out["event_source_arn"] = data["EventSourceArn"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("EventPattern") is not None:
        out["event_pattern"] = data["EventPattern"]
    if data.get("State") is not None:
        import capo_cloudwatch_events.types.archive_state

        out["state"] = (
            capo_cloudwatch_events.types.archive_state._deserialize_aws_json_1_1(
                data["State"]
            )
        )
    if data.get("StateReason") is not None:
        out["state_reason"] = data["StateReason"]
    if data.get("RetentionDays") is not None:
        out["retention_days"] = data["RetentionDays"]
    if data.get("SizeBytes") is not None:
        out["size_bytes"] = data["SizeBytes"]
    else:
        out["size_bytes"] = 0
    if data.get("EventCount") is not None:
        out["event_count"] = data["EventCount"]
    else:
        out["event_count"] = 0
    if data.get("CreationTime") is not None:
        import capo_cloudwatch_events.types.timestamp

        out["creation_time"] = (
            capo_cloudwatch_events.types.timestamp._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    return out
