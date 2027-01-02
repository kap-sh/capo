"""Generated from Smithy shape ``com.amazonaws.mgn#IdentificationHints``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.bounded_string
    import capo_mgn.types.ec2_instance_id


class IdentificationHints(TypedDict, closed=True):
    fqdn: NotRequired["capo_mgn.types.bounded_string.BoundedString"]
    """<p>FQDN address identification hint.</p>"""
    hostname: NotRequired["capo_mgn.types.bounded_string.BoundedString"]
    """<p>Hostname identification hint.</p>"""
    vm_ware_uuid: NotRequired["capo_mgn.types.bounded_string.BoundedString"]
    """<p>vmWare UUID identification hint.</p>"""
    aws_instance_id: NotRequired["capo_mgn.types.ec2_instance_id.EC2InstanceID"]
    """<p>AWS Instance ID identification hint.</p>"""
    vm_path: NotRequired["capo_mgn.types.bounded_string.BoundedString"]
    """<p>vCenter VM path identification hint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IdentificationHints:
    out: IdentificationHints = {}  # type: ignore[typeddict-item]
    if data.get("fqdn") is not None:
        out["fqdn"] = data["fqdn"]
    if data.get("hostname") is not None:
        out["hostname"] = data["hostname"]
    if data.get("vmWareUuid") is not None:
        out["vm_ware_uuid"] = data["vmWareUuid"]
    if data.get("awsInstanceID") is not None:
        out["aws_instance_id"] = data["awsInstanceID"]
    if data.get("vmPath") is not None:
        out["vm_path"] = data["vmPath"]
    return out
