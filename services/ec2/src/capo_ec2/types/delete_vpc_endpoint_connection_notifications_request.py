"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteVpcEndpointConnectionNotificationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.connection_notification_ids_list


class DeleteVpcEndpointConnectionNotificationsRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    connection_notification_ids: NotRequired[
        "capo_ec2.types.connection_notification_ids_list.ConnectionNotificationIdsList"
    ]
    """<p>The IDs of the notifications.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DeleteVpcEndpointConnectionNotificationsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "connection_notification_ids" in value:
        import capo_ec2.types.connection_notification_ids_list

        capo_ec2.types.connection_notification_ids_list._serialize_ec2_query(
            value["connection_notification_ids"],
            pairs,
            f"{key_prefix}ConnectionNotificationId",
        )
