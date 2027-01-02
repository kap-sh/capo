"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkInterfaceAttachmentChanges``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.integer
    import capo_ec2.types.network_interface_attachment_id


class NetworkInterfaceAttachmentChanges(TypedDict, closed=True):
    default_ena_queue_count: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>The default number of the ENA queues.</p>"""
    ena_queue_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of ENA queues to be created with the instance.</p>"""
    attachment_id: NotRequired[
        "capo_ec2.types.network_interface_attachment_id.NetworkInterfaceAttachmentId"
    ]
    """<p>The ID of the network interface attachment.</p>"""
    delete_on_termination: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the network interface is deleted when the instance is terminated.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: NetworkInterfaceAttachmentChanges, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "default_ena_queue_count" in value:
        pairs.append(
            (
                f"{key_prefix}DefaultEnaQueueCount",
                "true" if value["default_ena_queue_count"] else "false",
            )
        )
    if "ena_queue_count" in value:
        pairs.append((f"{key_prefix}EnaQueueCount", str(value["ena_queue_count"])))
    if "attachment_id" in value:
        pairs.append((f"{key_prefix}AttachmentId", str(value["attachment_id"])))
    if "delete_on_termination" in value:
        pairs.append(
            (
                f"{key_prefix}DeleteOnTermination",
                "true" if value["delete_on_termination"] else "false",
            )
        )
