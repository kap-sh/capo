"""Generated from Smithy shape ``com.amazonaws.route53#SubnetConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.availability_zone_id
    import capo_route_53.types.security_group_id_list
    import capo_route_53.types.subnet_id


class SubnetConfiguration(TypedDict, closed=True):
    subnet_id: "capo_route_53.types.subnet_id.SubnetId"
    """<p>The ID of the subnet that Route 53 uses to send health check requests.</p>"""
    availability_zone_id: "capo_route_53.types.availability_zone_id.AvailabilityZoneId"
    """<p>The ID of the Availability Zone that contains the subnet, for example <code>use1-az1</code>. Specify the Availability Zone ID, not the Availability Zone name.</p>"""
    security_group_id_list: (
        "capo_route_53.types.security_group_id_list.SecurityGroupIdList"
    )
    """<p>The IDs of the security groups in the same virtual private cloud (VPC) to associate with the network interfaces that Route 53 creates in this subnet. The security groups must allow outbound traffic to the endpoints that the health checks monitor.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: SubnetConfiguration, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "SubnetId").text = str(value["subnet_id"])
    SubElement(el, "AvailabilityZoneId").text = str(value["availability_zone_id"])
    import capo_route_53.types.security_group_id_list

    capo_route_53.types.security_group_id_list._serialize_xml(
        value["security_group_id_list"], el, "SecurityGroupIdList"
    )


def _deserialize_xml(el: Element) -> SubnetConfiguration:
    out: SubnetConfiguration = {}  # type: ignore[typeddict-item]
    child_subnet_id = el.find("SubnetId")
    if child_subnet_id is not None:
        out["subnet_id"] = str(child_subnet_id.text or "")
    else:
        out["subnet_id"] = ""
    child_availability_zone_id = el.find("AvailabilityZoneId")
    if child_availability_zone_id is not None:
        out["availability_zone_id"] = str(child_availability_zone_id.text or "")
    else:
        out["availability_zone_id"] = ""
    child_security_group_id_list = el.find("SecurityGroupIdList")
    if child_security_group_id_list is not None:
        import capo_route_53.types.security_group_id_list

        out["security_group_id_list"] = (
            capo_route_53.types.security_group_id_list._deserialize_xml(
                child_security_group_id_list
            )
        )
    else:
        out["security_group_id_list"] = []
    return out
