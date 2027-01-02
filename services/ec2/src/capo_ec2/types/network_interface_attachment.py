"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkInterfaceAttachment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.attachment_ena_srd_specification
    import capo_ec2.types.attachment_status
    import capo_ec2.types.boolean
    import capo_ec2.types.date_time
    import capo_ec2.types.integer
    import capo_ec2.types.string


class NetworkInterfaceAttachment(TypedDict, closed=True):
    attach_time: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The timestamp indicating when the attachment initiated.</p>"""
    attachment_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the network interface attachment.</p>"""
    delete_on_termination: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the network interface is deleted when the instance is terminated.</p>"""
    device_index: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The device index of the network interface attachment on the instance.</p>"""
    network_card_index: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The index of the network card.</p>"""
    instance_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the instance.</p>"""
    instance_owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Web Services account ID of the owner of the instance.</p>"""
    status: NotRequired["capo_ec2.types.attachment_status.AttachmentStatus"]
    """<p>The attachment state.</p>"""
    ena_srd_specification: NotRequired[
        "capo_ec2.types.attachment_ena_srd_specification.AttachmentEnaSrdSpecification"
    ]
    """<p>Configures ENA Express for the network interface that this action attaches to the instance.</p>"""
    ena_queue_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of ENA queues created with the instance.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> NetworkInterfaceAttachment:
    out: NetworkInterfaceAttachment = {}  # type: ignore[typeddict-item]
    child_attach_time = el.find("attachTime")
    if child_attach_time is not None:
        import capo_ec2.types.date_time

        out["attach_time"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_attach_time
        )
    child_attachment_id = el.find("attachmentId")
    if child_attachment_id is not None:
        out["attachment_id"] = str(child_attachment_id.text or "")
    child_delete_on_termination = el.find("deleteOnTermination")
    if child_delete_on_termination is not None:
        out["delete_on_termination"] = (
            child_delete_on_termination.text or ""
        ).lower() == "true"
    child_device_index = el.find("deviceIndex")
    if child_device_index is not None:
        out["device_index"] = int(child_device_index.text or "")
    child_network_card_index = el.find("networkCardIndex")
    if child_network_card_index is not None:
        out["network_card_index"] = int(child_network_card_index.text or "")
    child_instance_id = el.find("instanceId")
    if child_instance_id is not None:
        out["instance_id"] = str(child_instance_id.text or "")
    child_instance_owner_id = el.find("instanceOwnerId")
    if child_instance_owner_id is not None:
        out["instance_owner_id"] = str(child_instance_owner_id.text or "")
    child_status = el.find("status")
    if child_status is not None:
        import capo_ec2.types.attachment_status

        out["status"] = capo_ec2.types.attachment_status._deserialize_ec2_query(
            child_status
        )
    child_ena_srd_specification = el.find("enaSrdSpecification")
    if child_ena_srd_specification is not None:
        import capo_ec2.types.attachment_ena_srd_specification

        out["ena_srd_specification"] = (
            capo_ec2.types.attachment_ena_srd_specification._deserialize_ec2_query(
                child_ena_srd_specification
            )
        )
    child_ena_queue_count = el.find("enaQueueCount")
    if child_ena_queue_count is not None:
        out["ena_queue_count"] = int(child_ena_queue_count.text or "")
    return out
