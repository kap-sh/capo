"""Generated from Smithy shape ``com.amazonaws.ecs#Attachment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.attachment_details
    import capo_ecs.types.string


class Attachment(TypedDict, closed=True):
    id: NotRequired["capo_ecs.types.string.String"]
    """<p>The unique identifier for the attachment.</p>"""
    type: NotRequired["capo_ecs.types.string.String"]
    """<p>The type of the attachment, such as <code>ElasticNetworkInterface</code>, <code>Service Connect</code>, and <code>AmazonElasticBlockStorage</code>.</p>"""
    status: NotRequired["capo_ecs.types.string.String"]
    """<p> The status of the attachment. Valid values are <code>PRECREATED</code>, <code>CREATED</code>, <code>ATTACHING</code>, <code>ATTACHED</code>, <code>DETACHING</code>, <code>DETACHED</code>, <code>DELETED</code>, and <code>FAILED</code>.</p>"""
    details: NotRequired["capo_ecs.types.attachment_details.AttachmentDetails"]
    """<p>Details of the attachment.</p> <p>For elastic network interfaces, this includes the network interface ID, the MAC address, the subnet ID, and the private IPv4 address.</p> <p>For Service Connect services, this includes <code>portName</code>, <code>clientAliases</code>, <code>discoveryName</code>, and <code>ingressPortOverride</code>.</p> <p>For Elastic Block Storage, this includes <code>roleArn</code>, <code>deleteOnTermination</code>, <code>volumeName</code>, <code>volumeId</code>, and <code>statusReason</code> (only when the attachment fails to create or attach).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Attachment:
    out: Attachment = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("details") is not None:
        import capo_ecs.types.attachment_details

        out["details"] = capo_ecs.types.attachment_details._deserialize_aws_json_1_1(
            data["details"]
        )
    return out
