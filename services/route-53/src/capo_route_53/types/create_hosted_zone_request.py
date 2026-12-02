"""Generated from Smithy shape ``com.amazonaws.route53#CreateHostedZoneRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.change_guardrails
    import capo_route_53.types.dns_name
    import capo_route_53.types.hosted_zone_config
    import capo_route_53.types.nonce
    import capo_route_53.types.public_dns_fallback_enabled
    import capo_route_53.types.resource_id
    import capo_route_53.types.vpc


class CreateHostedZoneRequest(TypedDict, closed=True):
    name: "capo_route_53.types.dns_name.DNSName"
    """<p>The name of the domain. Specify a fully qualified domain name, for example, <i>www.example.com</i>. The trailing dot is optional; Amazon Route 53 assumes that the domain name is fully qualified. This means that Route 53 treats <i>www.example.com</i> (without a trailing dot) and <i>www.example.com.</i> (with a trailing dot) as identical.</p> <p>If you're creating a public hosted zone, this is the name you have registered with your DNS registrar. If your domain name is registered with a registrar other than Route 53, change the name servers for your domain to the set of <code>NameServers</code> that <code>CreateHostedZone</code> returns in <code>DelegationSet</code>.</p>"""
    vpc: NotRequired["capo_route_53.types.vpc.VPC"]
    """<p>(Private hosted zones only) A complex type that contains information about the Amazon VPC that you're associating with this hosted zone.</p> <p>You can specify only one Amazon VPC when you create a private hosted zone. If you are associating a VPC with a hosted zone with this request, the paramaters <code>VPCId</code> and <code>VPCRegion</code> are also required.</p> <p>To associate additional Amazon VPCs with the hosted zone, use <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_AssociateVPCWithHostedZone.html">AssociateVPCWithHostedZone</a> after you create a hosted zone.</p>"""
    caller_reference: "capo_route_53.types.nonce.Nonce"
    """<p>A unique string that identifies the request and that allows failed <code>CreateHostedZone</code> requests to be retried without the risk of executing the operation twice. You must use a unique <code>CallerReference</code> string every time you submit a <code>CreateHostedZone</code> request. <code>CallerReference</code> can be any unique string, for example, a date/time stamp.</p>"""
    hosted_zone_config: NotRequired[
        "capo_route_53.types.hosted_zone_config.HostedZoneConfig"
    ]
    """<p>(Optional) A complex type that contains the following optional values:</p> <ul> <li> <p>For public and private hosted zones, an optional comment</p> </li> <li> <p>For private hosted zones, an optional <code>PrivateZone</code> element</p> </li> </ul> <p>If you don't specify a comment or the <code>PrivateZone</code> element, omit <code>HostedZoneConfig</code> and the other elements.</p>"""
    delegation_set_id: NotRequired["capo_route_53.types.resource_id.ResourceId"]
    """<p>If you want to associate a reusable delegation set with this hosted zone, the ID that Amazon Route 53 assigned to the reusable delegation set when you created it. For more information about reusable delegation sets, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_CreateReusableDelegationSet.html">CreateReusableDelegationSet</a>.</p> <p>If you are using a reusable delegation set to create a public hosted zone for a subdomain, make sure that the parent hosted zone doesn't use one or more of the same name servers. If you have overlapping nameservers, the operation will cause a <code>ConflictingDomainsExist</code> error.</p>"""
    enable_public_dns_fallback: NotRequired[
        "capo_route_53.types.public_dns_fallback_enabled.PublicDNSFallbackEnabled"
    ]
    """<p>Specifies whether to enable public DNS fallback for the hosted zone. When public DNS fallback is enabled and a query for a domain name in the private hosted zone matches no existing name (<code>NXDOMAIN</code>), Route 53 retries the query against public DNS instead of returning a negative response. Fallback does not occur when the name exists but has no record of the requested type.</p> <p>Set to <code>true</code> to enable public DNS fallback, or <code>false</code> to disable it. The default is <code>false</code>.</p> <p>Public DNS fallback is supported only for private hosted zones. If you specify <code>true</code> for a public hosted zone, the request fails with an <code>InvalidInput</code> error.</p>"""
    change_guardrails: NotRequired[
        "capo_route_53.types.change_guardrails.ChangeGuardrails"
    ]
    """<p>Specify the optional Change Guardrails to turn on for the hosted zone. Each entry specifies the name and status of a guardrail. For the guardrail names and statuses, see <code>ChangeGuardrail</code>.</p> <p>Route 53 turns on the guardrails that the tier of the hosted zone includes, so you don't need to specify them. If you turn on a guardrail that the tier doesn't offer, Route 53 returns an <code>InvalidInput</code> error.</p>"""


# --- restXml ser/de ---
def serialize_xml(value: CreateHostedZoneRequest, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "Name").text = str(value["name"])
    if "vpc" in value:
        import capo_route_53.types.vpc

        capo_route_53.types.vpc.serialize_xml(value["vpc"], el, "VPC")
    SubElement(el, "CallerReference").text = str(value["caller_reference"])
    if "hosted_zone_config" in value:
        import capo_route_53.types.hosted_zone_config

        capo_route_53.types.hosted_zone_config.serialize_xml(
            value["hosted_zone_config"], el, "HostedZoneConfig"
        )
    if "delegation_set_id" in value:
        SubElement(el, "DelegationSetId").text = str(value["delegation_set_id"])
    if "enable_public_dns_fallback" in value:
        SubElement(el, "EnablePublicDNSFallback").text = (
            "true" if value["enable_public_dns_fallback"] else "false"
        )
    if "change_guardrails" in value:
        import capo_route_53.types.change_guardrails

        capo_route_53.types.change_guardrails.serialize_xml(
            value["change_guardrails"], el, "ChangeGuardrails"
        )


def deserialize_xml(el: Element) -> CreateHostedZoneRequest:
    out: CreateHostedZoneRequest = {}  # type: ignore[typeddict-item]
    child_name = el.find("Name")
    if child_name is not None:
        out["name"] = str(child_name.text or "")
    else:
        out["name"] = ""
    child_vpc = el.find("VPC")
    if child_vpc is not None:
        import capo_route_53.types.vpc

        out["vpc"] = capo_route_53.types.vpc.deserialize_xml(child_vpc)
    child_caller_reference = el.find("CallerReference")
    if child_caller_reference is not None:
        out["caller_reference"] = str(child_caller_reference.text or "")
    else:
        out["caller_reference"] = ""
    child_hosted_zone_config = el.find("HostedZoneConfig")
    if child_hosted_zone_config is not None:
        import capo_route_53.types.hosted_zone_config

        out["hosted_zone_config"] = (
            capo_route_53.types.hosted_zone_config.deserialize_xml(
                child_hosted_zone_config
            )
        )
    child_delegation_set_id = el.find("DelegationSetId")
    if child_delegation_set_id is not None:
        out["delegation_set_id"] = str(child_delegation_set_id.text or "")
    child_enable_public_dns_fallback = el.find("EnablePublicDNSFallback")
    if child_enable_public_dns_fallback is not None:
        out["enable_public_dns_fallback"] = (
            child_enable_public_dns_fallback.text or ""
        ).lower() == "true"
    child_change_guardrails = el.find("ChangeGuardrails")
    if child_change_guardrails is not None:
        import capo_route_53.types.change_guardrails

        out["change_guardrails"] = (
            capo_route_53.types.change_guardrails.deserialize_xml(
                child_change_guardrails
            )
        )
    return out
