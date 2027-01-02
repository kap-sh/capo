"""Generated from Smithy shape ``com.amazonaws.route53#HealthCheckSourceConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.subnet_configuration_list
    import capo_route_53.types.vpc_id


class HealthCheckSourceConfig(TypedDict, closed=True):
    vpc_id: "capo_route_53.types.vpc_id.VPCId"
    """<p>The ID of the virtual private cloud (VPC) that contains the subnets for the health check source. All subnets in <code>SubnetConfigurationList</code> must belong to this VPC.</p>"""
    subnet_configuration_list: (
        "capo_route_53.types.subnet_configuration_list.SubnetConfigurationList"
    )
    """<p>A complex type that contains two or three <code>SubnetConfiguration</code> elements, one in each Availability Zone that Route 53 uses for private endpoint health checks in the Amazon Web Services Region. The Availability Zones must be distinct. Route 53 creates network interfaces in each subnet and sends health check requests from all of them.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: HealthCheckSourceConfig, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "VpcId").text = str(value["vpc_id"])
    import capo_route_53.types.subnet_configuration_list

    capo_route_53.types.subnet_configuration_list._serialize_xml(
        value["subnet_configuration_list"], el, "SubnetConfigurationList"
    )


def _deserialize_xml(el: Element) -> HealthCheckSourceConfig:
    out: HealthCheckSourceConfig = {}  # type: ignore[typeddict-item]
    child_vpc_id = el.find("VpcId")
    if child_vpc_id is not None:
        out["vpc_id"] = str(child_vpc_id.text or "")
    else:
        out["vpc_id"] = ""
    child_subnet_configuration_list = el.find("SubnetConfigurationList")
    if child_subnet_configuration_list is not None:
        import capo_route_53.types.subnet_configuration_list

        out["subnet_configuration_list"] = (
            capo_route_53.types.subnet_configuration_list._deserialize_xml(
                child_subnet_configuration_list
            )
        )
    else:
        out["subnet_configuration_list"] = []
    return out
