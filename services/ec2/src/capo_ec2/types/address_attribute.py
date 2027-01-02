"""Generated from Smithy shape ``com.amazonaws.ec2#AddressAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.allocation_id
    import capo_ec2.types.ptr_update_status
    import capo_ec2.types.public_ip_address
    import capo_ec2.types.string


class AddressAttribute(TypedDict, closed=True):
    public_ip: NotRequired["capo_ec2.types.public_ip_address.PublicIpAddress"]
    """<p>The public IP address.</p>"""
    allocation_id: NotRequired["capo_ec2.types.allocation_id.AllocationId"]
    """<p>[EC2-VPC] The allocation ID.</p>"""
    ptr_record: NotRequired["capo_ec2.types.string.String"]
    """<p>The pointer (PTR) record for the IP address.</p>"""
    ptr_record_update: NotRequired["capo_ec2.types.ptr_update_status.PtrUpdateStatus"]
    """<p>The updated PTR record for the IP address.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AddressAttribute:
    out: AddressAttribute = {}  # type: ignore[typeddict-item]
    child_public_ip = el.find("publicIp")
    if child_public_ip is not None:
        out["public_ip"] = str(child_public_ip.text or "")
    child_allocation_id = el.find("allocationId")
    if child_allocation_id is not None:
        out["allocation_id"] = str(child_allocation_id.text or "")
    child_ptr_record = el.find("ptrRecord")
    if child_ptr_record is not None:
        out["ptr_record"] = str(child_ptr_record.text or "")
    child_ptr_record_update = el.find("ptrRecordUpdate")
    if child_ptr_record_update is not None:
        import capo_ec2.types.ptr_update_status

        out["ptr_record_update"] = (
            capo_ec2.types.ptr_update_status._deserialize_ec2_query(
                child_ptr_record_update
            )
        )
    return out
