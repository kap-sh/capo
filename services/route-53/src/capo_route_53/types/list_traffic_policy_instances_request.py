"""Generated from Smithy shape ``com.amazonaws.route53#ListTrafficPolicyInstancesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.dns_name
    import capo_route_53.types.resource_id
    import capo_route_53.types.rr_type


class ListTrafficPolicyInstancesRequest(TypedDict, closed=True):
    hosted_zone_id_marker: NotRequired["capo_route_53.types.resource_id.ResourceId"]
    """<p>If the value of <code>IsTruncated</code> in the previous response was <code>true</code>, you have more traffic policy instances. To get more traffic policy instances, submit another <code>ListTrafficPolicyInstances</code> request. For the value of <code>HostedZoneId</code>, specify the value of <code>HostedZoneIdMarker</code> from the previous response, which is the hosted zone ID of the first traffic policy instance in the next group of traffic policy instances.</p> <p>If the value of <code>IsTruncated</code> in the previous response was <code>false</code>, there are no more traffic policy instances to get.</p>"""
    traffic_policy_instance_name_marker: NotRequired[
        "capo_route_53.types.dns_name.DNSName"
    ]
    """<p>If the value of <code>IsTruncated</code> in the previous response was <code>true</code>, you have more traffic policy instances. To get more traffic policy instances, submit another <code>ListTrafficPolicyInstances</code> request. For the value of <code>trafficpolicyinstancename</code>, specify the value of <code>TrafficPolicyInstanceNameMarker</code> from the previous response, which is the name of the first traffic policy instance in the next group of traffic policy instances.</p> <p>If the value of <code>IsTruncated</code> in the previous response was <code>false</code>, there are no more traffic policy instances to get.</p>"""
    traffic_policy_instance_type_marker: NotRequired[
        "capo_route_53.types.rr_type.RRType"
    ]
    """<p>If the value of <code>IsTruncated</code> in the previous response was <code>true</code>, you have more traffic policy instances. To get more traffic policy instances, submit another <code>ListTrafficPolicyInstances</code> request. For the value of <code>trafficpolicyinstancetype</code>, specify the value of <code>TrafficPolicyInstanceTypeMarker</code> from the previous response, which is the type of the first traffic policy instance in the next group of traffic policy instances.</p> <p>If the value of <code>IsTruncated</code> in the previous response was <code>false</code>, there are no more traffic policy instances to get.</p>"""
    max_items: NotRequired["int"]
    """<p>The maximum number of traffic policy instances that you want Amazon Route 53 to return in response to a <code>ListTrafficPolicyInstances</code> request. If you have more than <code>MaxItems</code> traffic policy instances, the value of the <code>IsTruncated</code> element in the response is <code>true</code>, and the values of <code>HostedZoneIdMarker</code>, <code>TrafficPolicyInstanceNameMarker</code>, and <code>TrafficPolicyInstanceTypeMarker</code> represent the first traffic policy instance in the next group of <code>MaxItems</code> traffic policy instances.</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: ListTrafficPolicyInstancesRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> ListTrafficPolicyInstancesRequest:
    out: ListTrafficPolicyInstancesRequest = {}  # type: ignore[typeddict-item]
    child_hosted_zone_id_marker = el.find("HostedZoneIdMarker")
    if child_hosted_zone_id_marker is not None:
        out["hosted_zone_id_marker"] = str(child_hosted_zone_id_marker.text or "")
    child_traffic_policy_instance_name_marker = el.find(
        "TrafficPolicyInstanceNameMarker"
    )
    if child_traffic_policy_instance_name_marker is not None:
        out["traffic_policy_instance_name_marker"] = str(
            child_traffic_policy_instance_name_marker.text or ""
        )
    child_traffic_policy_instance_type_marker = el.find(
        "TrafficPolicyInstanceTypeMarker"
    )
    if child_traffic_policy_instance_type_marker is not None:
        import capo_route_53.types.rr_type

        out["traffic_policy_instance_type_marker"] = (
            capo_route_53.types.rr_type.deserialize_xml(
                child_traffic_policy_instance_type_marker
            )
        )
    child_max_items = el.find("MaxItems")
    if child_max_items is not None:
        out["max_items"] = int(child_max_items.text or "")
    return out
