"""Generated from Smithy shape ``com.amazonaws.ec2#PathComponent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.additional_detail_list
    import capo_ec2.types.analysis_acl_rule
    import capo_ec2.types.analysis_component
    import capo_ec2.types.analysis_packet_header
    import capo_ec2.types.analysis_route_table_route
    import capo_ec2.types.analysis_security_group_rule
    import capo_ec2.types.analysis_transit_gateway_policy_table_entry
    import capo_ec2.types.explanation_list
    import capo_ec2.types.firewall_stateful_rule
    import capo_ec2.types.firewall_stateless_rule
    import capo_ec2.types.integer
    import capo_ec2.types.string
    import capo_ec2.types.transit_gateway_route_table_route


class PathComponent(TypedDict, closed=True):
    sequence_number: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The sequence number.</p>"""
    acl_rule: NotRequired["capo_ec2.types.analysis_acl_rule.AnalysisAclRule"]
    """<p>The network ACL rule.</p>"""
    attached_to: NotRequired["capo_ec2.types.analysis_component.AnalysisComponent"]
    """<p>The resource to which the path component is attached.</p>"""
    component: NotRequired["capo_ec2.types.analysis_component.AnalysisComponent"]
    """<p>The component.</p>"""
    destination_vpc: NotRequired["capo_ec2.types.analysis_component.AnalysisComponent"]
    """<p>The destination VPC.</p>"""
    outbound_header: NotRequired[
        "capo_ec2.types.analysis_packet_header.AnalysisPacketHeader"
    ]
    """<p>The outbound header.</p>"""
    inbound_header: NotRequired[
        "capo_ec2.types.analysis_packet_header.AnalysisPacketHeader"
    ]
    """<p>The inbound header.</p>"""
    route_table_route: NotRequired[
        "capo_ec2.types.analysis_route_table_route.AnalysisRouteTableRoute"
    ]
    """<p>The route table route.</p>"""
    security_group_rule: NotRequired[
        "capo_ec2.types.analysis_security_group_rule.AnalysisSecurityGroupRule"
    ]
    """<p>The security group rule.</p>"""
    source_vpc: NotRequired["capo_ec2.types.analysis_component.AnalysisComponent"]
    """<p>The source VPC.</p>"""
    subnet: NotRequired["capo_ec2.types.analysis_component.AnalysisComponent"]
    """<p>The subnet.</p>"""
    vpc: NotRequired["capo_ec2.types.analysis_component.AnalysisComponent"]
    """<p>The component VPC.</p>"""
    additional_details: NotRequired[
        "capo_ec2.types.additional_detail_list.AdditionalDetailList"
    ]
    """<p>The additional details.</p>"""
    transit_gateway: NotRequired["capo_ec2.types.analysis_component.AnalysisComponent"]
    """<p>The transit gateway.</p>"""
    transit_gateway_route_table_route: NotRequired[
        "capo_ec2.types.transit_gateway_route_table_route.TransitGatewayRouteTableRoute"
    ]
    """<p>The route in a transit gateway route table.</p>"""
    transit_gateway_policy_table_entry: NotRequired[
        "capo_ec2.types.analysis_transit_gateway_policy_table_entry.AnalysisTransitGatewayPolicyTableEntry"
    ]
    """<p>The entry in a transit gateway policy table.</p>"""
    explanations: NotRequired["capo_ec2.types.explanation_list.ExplanationList"]
    """<p>The explanation codes.</p>"""
    elastic_load_balancer_listener: NotRequired[
        "capo_ec2.types.analysis_component.AnalysisComponent"
    ]
    """<p>The load balancer listener.</p>"""
    firewall_stateless_rule: NotRequired[
        "capo_ec2.types.firewall_stateless_rule.FirewallStatelessRule"
    ]
    """<p>The Network Firewall stateless rule.</p>"""
    firewall_stateful_rule: NotRequired[
        "capo_ec2.types.firewall_stateful_rule.FirewallStatefulRule"
    ]
    """<p>The Network Firewall stateful rule.</p>"""
    service_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the VPC endpoint service.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PathComponent:
    out: PathComponent = {}  # type: ignore[typeddict-item]
    child_sequence_number = el.find("sequenceNumber")
    if child_sequence_number is not None:
        out["sequence_number"] = int(child_sequence_number.text or "")
    child_acl_rule = el.find("aclRule")
    if child_acl_rule is not None:
        import capo_ec2.types.analysis_acl_rule

        out["acl_rule"] = capo_ec2.types.analysis_acl_rule._deserialize_ec2_query(
            child_acl_rule
        )
    child_attached_to = el.find("attachedTo")
    if child_attached_to is not None:
        import capo_ec2.types.analysis_component

        out["attached_to"] = capo_ec2.types.analysis_component._deserialize_ec2_query(
            child_attached_to
        )
    child_component = el.find("component")
    if child_component is not None:
        import capo_ec2.types.analysis_component

        out["component"] = capo_ec2.types.analysis_component._deserialize_ec2_query(
            child_component
        )
    child_destination_vpc = el.find("destinationVpc")
    if child_destination_vpc is not None:
        import capo_ec2.types.analysis_component

        out["destination_vpc"] = (
            capo_ec2.types.analysis_component._deserialize_ec2_query(
                child_destination_vpc
            )
        )
    child_outbound_header = el.find("outboundHeader")
    if child_outbound_header is not None:
        import capo_ec2.types.analysis_packet_header

        out["outbound_header"] = (
            capo_ec2.types.analysis_packet_header._deserialize_ec2_query(
                child_outbound_header
            )
        )
    child_inbound_header = el.find("inboundHeader")
    if child_inbound_header is not None:
        import capo_ec2.types.analysis_packet_header

        out["inbound_header"] = (
            capo_ec2.types.analysis_packet_header._deserialize_ec2_query(
                child_inbound_header
            )
        )
    child_route_table_route = el.find("routeTableRoute")
    if child_route_table_route is not None:
        import capo_ec2.types.analysis_route_table_route

        out["route_table_route"] = (
            capo_ec2.types.analysis_route_table_route._deserialize_ec2_query(
                child_route_table_route
            )
        )
    child_security_group_rule = el.find("securityGroupRule")
    if child_security_group_rule is not None:
        import capo_ec2.types.analysis_security_group_rule

        out["security_group_rule"] = (
            capo_ec2.types.analysis_security_group_rule._deserialize_ec2_query(
                child_security_group_rule
            )
        )
    child_source_vpc = el.find("sourceVpc")
    if child_source_vpc is not None:
        import capo_ec2.types.analysis_component

        out["source_vpc"] = capo_ec2.types.analysis_component._deserialize_ec2_query(
            child_source_vpc
        )
    child_subnet = el.find("subnet")
    if child_subnet is not None:
        import capo_ec2.types.analysis_component

        out["subnet"] = capo_ec2.types.analysis_component._deserialize_ec2_query(
            child_subnet
        )
    child_vpc = el.find("vpc")
    if child_vpc is not None:
        import capo_ec2.types.analysis_component

        out["vpc"] = capo_ec2.types.analysis_component._deserialize_ec2_query(child_vpc)
    child_additional_details = el.find("additionalDetailSet")
    if child_additional_details is not None:
        import capo_ec2.types.additional_detail_list

        out["additional_details"] = (
            capo_ec2.types.additional_detail_list._deserialize_ec2_query(
                child_additional_details
            )
        )
    child_transit_gateway = el.find("transitGateway")
    if child_transit_gateway is not None:
        import capo_ec2.types.analysis_component

        out["transit_gateway"] = (
            capo_ec2.types.analysis_component._deserialize_ec2_query(
                child_transit_gateway
            )
        )
    child_transit_gateway_route_table_route = el.find("transitGatewayRouteTableRoute")
    if child_transit_gateway_route_table_route is not None:
        import capo_ec2.types.transit_gateway_route_table_route

        out["transit_gateway_route_table_route"] = (
            capo_ec2.types.transit_gateway_route_table_route._deserialize_ec2_query(
                child_transit_gateway_route_table_route
            )
        )
    child_transit_gateway_policy_table_entry = el.find("transitGatewayPolicyTableEntry")
    if child_transit_gateway_policy_table_entry is not None:
        import capo_ec2.types.analysis_transit_gateway_policy_table_entry

        out["transit_gateway_policy_table_entry"] = (
            capo_ec2.types.analysis_transit_gateway_policy_table_entry._deserialize_ec2_query(
                child_transit_gateway_policy_table_entry
            )
        )
    child_explanations = el.find("explanationSet")
    if child_explanations is not None:
        import capo_ec2.types.explanation_list

        out["explanations"] = capo_ec2.types.explanation_list._deserialize_ec2_query(
            child_explanations
        )
    child_elastic_load_balancer_listener = el.find("elasticLoadBalancerListener")
    if child_elastic_load_balancer_listener is not None:
        import capo_ec2.types.analysis_component

        out["elastic_load_balancer_listener"] = (
            capo_ec2.types.analysis_component._deserialize_ec2_query(
                child_elastic_load_balancer_listener
            )
        )
    child_firewall_stateless_rule = el.find("firewallStatelessRule")
    if child_firewall_stateless_rule is not None:
        import capo_ec2.types.firewall_stateless_rule

        out["firewall_stateless_rule"] = (
            capo_ec2.types.firewall_stateless_rule._deserialize_ec2_query(
                child_firewall_stateless_rule
            )
        )
    child_firewall_stateful_rule = el.find("firewallStatefulRule")
    if child_firewall_stateful_rule is not None:
        import capo_ec2.types.firewall_stateful_rule

        out["firewall_stateful_rule"] = (
            capo_ec2.types.firewall_stateful_rule._deserialize_ec2_query(
                child_firewall_stateful_rule
            )
        )
    child_service_name = el.find("serviceName")
    if child_service_name is not None:
        out["service_name"] = str(child_service_name.text or "")
    return out
