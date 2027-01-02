"""Generated from Smithy shape ``com.amazonaws.route53#ListHostedZonesByNameResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.dns_name
    import capo_route_53.types.hosted_zones
    import capo_route_53.types.page_truncated
    import capo_route_53.types.resource_id


class ListHostedZonesByNameResponse(TypedDict, closed=True):
    hosted_zones: "capo_route_53.types.hosted_zones.HostedZones"
    """<p>A complex type that contains general information about the hosted zone.</p>"""
    dns_name: NotRequired["capo_route_53.types.dns_name.DNSName"]
    """<p>For the second and subsequent calls to <code>ListHostedZonesByName</code>, <code>DNSName</code> is the value that you specified for the <code>dnsname</code> parameter in the request that produced the current response.</p>"""
    hosted_zone_id: NotRequired["capo_route_53.types.resource_id.ResourceId"]
    """<p>The ID that Amazon Route 53 assigned to the hosted zone when you created it.</p>"""
    is_truncated: "capo_route_53.types.page_truncated.PageTruncated"
    """<p>A flag that indicates whether there are more hosted zones to be listed. If the response was truncated, you can get the next group of <code>maxitems</code> hosted zones by calling <code>ListHostedZonesByName</code> again and specifying the values of <code>NextDNSName</code> and <code>NextHostedZoneId</code> elements in the <code>dnsname</code> and <code>hostedzoneid</code> parameters.</p>"""
    next_dns_name: NotRequired["capo_route_53.types.dns_name.DNSName"]
    """<p>If <code>IsTruncated</code> is true, the value of <code>NextDNSName</code> is the name of the first hosted zone in the next group of <code>maxitems</code> hosted zones. Call <code>ListHostedZonesByName</code> again and specify the value of <code>NextDNSName</code> and <code>NextHostedZoneId</code> in the <code>dnsname</code> and <code>hostedzoneid</code> parameters, respectively.</p> <p>This element is present only if <code>IsTruncated</code> is <code>true</code>.</p>"""
    next_hosted_zone_id: NotRequired["capo_route_53.types.resource_id.ResourceId"]
    """<p>If <code>IsTruncated</code> is <code>true</code>, the value of <code>NextHostedZoneId</code> identifies the first hosted zone in the next group of <code>maxitems</code> hosted zones. Call <code>ListHostedZonesByName</code> again and specify the value of <code>NextDNSName</code> and <code>NextHostedZoneId</code> in the <code>dnsname</code> and <code>hostedzoneid</code> parameters, respectively.</p> <p>This element is present only if <code>IsTruncated</code> is <code>true</code>.</p>"""
    max_items: "int"
    """<p>The value that you specified for the <code>maxitems</code> parameter in the call to <code>ListHostedZonesByName</code> that produced the current response.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListHostedZonesByNameResponse:
    out: ListHostedZonesByNameResponse = {}  # type: ignore[typeddict-item]
    child_hosted_zones = el.find("HostedZones")
    if child_hosted_zones is not None:
        import capo_route_53.types.hosted_zones

        out["hosted_zones"] = capo_route_53.types.hosted_zones._deserialize_xml(
            child_hosted_zones
        )
    else:
        out["hosted_zones"] = []
    child_dns_name = el.find("DNSName")
    if child_dns_name is not None:
        out["dns_name"] = str(child_dns_name.text or "")
    child_hosted_zone_id = el.find("HostedZoneId")
    if child_hosted_zone_id is not None:
        out["hosted_zone_id"] = str(child_hosted_zone_id.text or "")
    child_is_truncated = el.find("IsTruncated")
    if child_is_truncated is not None:
        out["is_truncated"] = (child_is_truncated.text or "").lower() == "true"
    else:
        out["is_truncated"] = False
    child_next_dns_name = el.find("NextDNSName")
    if child_next_dns_name is not None:
        out["next_dns_name"] = str(child_next_dns_name.text or "")
    child_next_hosted_zone_id = el.find("NextHostedZoneId")
    if child_next_hosted_zone_id is not None:
        out["next_hosted_zone_id"] = str(child_next_hosted_zone_id.text or "")
    child_max_items = el.find("MaxItems")
    if child_max_items is not None:
        out["max_items"] = int(child_max_items.text or "")
    else:
        out["max_items"] = 0
    return out
