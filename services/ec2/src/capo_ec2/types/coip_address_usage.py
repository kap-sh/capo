"""Generated from Smithy shape ``com.amazonaws.ec2#CoipAddressUsage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class CoipAddressUsage(TypedDict, closed=True):
    allocation_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The allocation ID of the address.</p>"""
    aws_account_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Web Services account ID.</p>"""
    aws_service: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Web Services service.</p>"""
    co_ip: NotRequired["capo_ec2.types.string.String"]
    """<p>The customer-owned IP address.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CoipAddressUsage:
    out: CoipAddressUsage = {}  # type: ignore[typeddict-item]
    child_allocation_id = el.find("allocationId")
    if child_allocation_id is not None:
        out["allocation_id"] = str(child_allocation_id.text or "")
    child_aws_account_id = el.find("awsAccountId")
    if child_aws_account_id is not None:
        out["aws_account_id"] = str(child_aws_account_id.text or "")
    child_aws_service = el.find("awsService")
    if child_aws_service is not None:
        out["aws_service"] = str(child_aws_service.text or "")
    child_co_ip = el.find("coIp")
    if child_co_ip is not None:
        out["co_ip"] = str(child_co_ip.text or "")
    return out
