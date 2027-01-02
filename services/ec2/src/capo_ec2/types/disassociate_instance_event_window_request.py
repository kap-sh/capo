"""Generated from Smithy shape ``com.amazonaws.ec2#DisassociateInstanceEventWindowRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.instance_event_window_disassociation_request
    import capo_ec2.types.instance_event_window_id


class DisassociateInstanceEventWindowRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    instance_event_window_id: NotRequired[
        "capo_ec2.types.instance_event_window_id.InstanceEventWindowId"
    ]
    """<p>The ID of the event window.</p>"""
    association_target: NotRequired[
        "capo_ec2.types.instance_event_window_disassociation_request.InstanceEventWindowDisassociationRequest"
    ]
    """<p>One or more targets to disassociate from the specified event window.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DisassociateInstanceEventWindowRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "instance_event_window_id" in value:
        pairs.append(
            (
                f"{key_prefix}InstanceEventWindowId",
                str(value["instance_event_window_id"]),
            )
        )
    if "association_target" in value:
        import capo_ec2.types.instance_event_window_disassociation_request

        capo_ec2.types.instance_event_window_disassociation_request._serialize_ec2_query(
            value["association_target"], pairs, f"{key_prefix}AssociationTarget"
        )
