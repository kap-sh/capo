"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteInstanceEventWindowRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.instance_event_window_id


class DeleteInstanceEventWindowRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    force_delete: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Specify <code>true</code> to force delete the event window. Use the force delete parameter if the event window is currently associated with targets.</p>"""
    instance_event_window_id: NotRequired[
        "capo_ec2.types.instance_event_window_id.InstanceEventWindowId"
    ]
    """<p>The ID of the event window.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DeleteInstanceEventWindowRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "force_delete" in value:
        pairs.append(
            (f"{key_prefix}ForceDelete", "true" if value["force_delete"] else "false")
        )
    if "instance_event_window_id" in value:
        pairs.append(
            (
                f"{key_prefix}InstanceEventWindowId",
                str(value["instance_event_window_id"]),
            )
        )
