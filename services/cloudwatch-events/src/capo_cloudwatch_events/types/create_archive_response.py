"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#CreateArchiveResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.archive_arn
    import capo_cloudwatch_events.types.archive_state
    import capo_cloudwatch_events.types.archive_state_reason
    import capo_cloudwatch_events.types.timestamp


class CreateArchiveResponse(TypedDict, closed=True):
    archive_arn: NotRequired["capo_cloudwatch_events.types.archive_arn.ArchiveArn"]
    """<p>The ARN of the archive that was created.</p>"""
    state: NotRequired["capo_cloudwatch_events.types.archive_state.ArchiveState"]
    """<p>The state of the archive that was created.</p>"""
    state_reason: NotRequired[
        "capo_cloudwatch_events.types.archive_state_reason.ArchiveStateReason"
    ]
    """<p>The reason that the archive is in the state.</p>"""
    creation_time: NotRequired["capo_cloudwatch_events.types.timestamp.Timestamp"]
    """<p>The time at which the archive was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateArchiveResponse:
    out: CreateArchiveResponse = {}  # type: ignore[typeddict-item]
    if data.get("ArchiveArn") is not None:
        out["archive_arn"] = data["ArchiveArn"]
    if data.get("State") is not None:
        import capo_cloudwatch_events.types.archive_state

        out["state"] = (
            capo_cloudwatch_events.types.archive_state._deserialize_aws_json_1_1(
                data["State"]
            )
        )
    if data.get("StateReason") is not None:
        out["state_reason"] = data["StateReason"]
    if data.get("CreationTime") is not None:
        import capo_cloudwatch_events.types.timestamp

        out["creation_time"] = (
            capo_cloudwatch_events.types.timestamp._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    return out
