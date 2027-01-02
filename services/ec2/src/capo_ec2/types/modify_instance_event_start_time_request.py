"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyInstanceEventStartTimeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.date_time
    import capo_ec2.types.instance_id
    import capo_ec2.types.string


class ModifyInstanceEventStartTimeRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    instance_id: NotRequired["capo_ec2.types.instance_id.InstanceId"]
    """<p>The ID of the instance with the scheduled event.</p>"""
    instance_event_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the event whose date and time you are modifying.</p>"""
    not_before: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The new date and time when the event will take place.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyInstanceEventStartTimeRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "instance_id" in value:
        pairs.append((f"{key_prefix}InstanceId", str(value["instance_id"])))
    if "instance_event_id" in value:
        pairs.append((f"{key_prefix}InstanceEventId", str(value["instance_event_id"])))
    if "not_before" in value:
        import capo_ec2.types.date_time

        capo_ec2.types.date_time._serialize_ec2_query(
            value["not_before"], pairs, f"{key_prefix}NotBefore"
        )
