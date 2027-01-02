"""Generated from Smithy shape ``com.amazonaws.ec2#AnalysisLoadBalancerTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.analysis_component
    import capo_ec2.types.ip_address
    import capo_ec2.types.port
    import capo_ec2.types.string


class AnalysisLoadBalancerTarget(TypedDict, closed=True):
    address: NotRequired["capo_ec2.types.ip_address.IpAddress"]
    """<p>The IP address.</p>"""
    availability_zone: NotRequired["capo_ec2.types.string.String"]
    """<p>The Availability Zone.</p>"""
    availability_zone_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Availability Zone.</p>"""
    instance: NotRequired["capo_ec2.types.analysis_component.AnalysisComponent"]
    """<p>Information about the instance.</p>"""
    port: NotRequired["capo_ec2.types.port.Port"]
    """<p>The port on which the target is listening.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AnalysisLoadBalancerTarget:
    out: AnalysisLoadBalancerTarget = {}  # type: ignore[typeddict-item]
    child_address = el.find("address")
    if child_address is not None:
        out["address"] = str(child_address.text or "")
    child_availability_zone = el.find("availabilityZone")
    if child_availability_zone is not None:
        out["availability_zone"] = str(child_availability_zone.text or "")
    child_availability_zone_id = el.find("availabilityZoneId")
    if child_availability_zone_id is not None:
        out["availability_zone_id"] = str(child_availability_zone_id.text or "")
    child_instance = el.find("instance")
    if child_instance is not None:
        import capo_ec2.types.analysis_component

        out["instance"] = capo_ec2.types.analysis_component._deserialize_ec2_query(
            child_instance
        )
    child_port = el.find("port")
    if child_port is not None:
        out["port"] = int(child_port.text or "")
    return out
