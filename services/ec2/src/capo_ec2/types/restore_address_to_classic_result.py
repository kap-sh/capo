"""Generated from Smithy shape ``com.amazonaws.ec2#RestoreAddressToClassicResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.status
    import capo_ec2.types.string


class RestoreAddressToClassicResult(TypedDict, closed=True):
    public_ip: NotRequired["capo_ec2.types.string.String"]
    """<p>The Elastic IP address.</p>"""
    status: NotRequired["capo_ec2.types.status.Status"]
    """<p>The move status for the IP address.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> RestoreAddressToClassicResult:
    out: RestoreAddressToClassicResult = {}  # type: ignore[typeddict-item]
    child_public_ip = el.find("publicIp")
    if child_public_ip is not None:
        out["public_ip"] = str(child_public_ip.text or "")
    child_status = el.find("status")
    if child_status is not None:
        import capo_ec2.types.status

        out["status"] = capo_ec2.types.status._deserialize_ec2_query(child_status)
    return out
