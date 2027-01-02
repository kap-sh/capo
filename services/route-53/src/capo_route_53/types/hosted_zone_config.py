"""Generated from Smithy shape ``com.amazonaws.route53#HostedZoneConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.hosted_zone_tier
    import capo_route_53.types.is_private_zone
    import capo_route_53.types.resource_description


class HostedZoneConfig(TypedDict, closed=True):
    comment: NotRequired["capo_route_53.types.resource_description.ResourceDescription"]
    """<p>Any comments that you want to include about the hosted zone.</p>"""
    private_zone: "capo_route_53.types.is_private_zone.IsPrivateZone"
    """<p>A value that indicates whether this is a private hosted zone.</p>"""
    hosted_zone_tier: NotRequired["capo_route_53.types.hosted_zone_tier.HostedZoneTier"]
    """<p>The tier of the hosted zone. The tier controls which features you get and which optional features you can turn on. Valid values are the following:</p> <dl> <dt>STANDARD</dt> <dd> <p> <code>STANDARD</code> is the default tier for new hosted zones.</p> </dd> <dt>ADVANCED</dt> <dd> <p> <code>ADVANCED</code> is a tier that includes Change History and offers more optional features.</p> </dd> </dl> <p>If you don't specify a tier when you create a hosted zone, Route 53 uses <code>STANDARD</code>. Route 53 always returns this value. For pricing information, see Amazon Route 53 pricing on the <a href="https://aws.amazon.com/route53/pricing/">AWS website</a>.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: HostedZoneConfig, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "comment" in value:
        SubElement(el, "Comment").text = str(value["comment"])
    SubElement(el, "PrivateZone").text = (
        "true" if value.get("private_zone", False) else "false"
    )
    if "hosted_zone_tier" in value:
        import capo_route_53.types.hosted_zone_tier

        capo_route_53.types.hosted_zone_tier._serialize_xml(
            value["hosted_zone_tier"], el, "HostedZoneTier"
        )


def _deserialize_xml(el: Element) -> HostedZoneConfig:
    out: HostedZoneConfig = {}  # type: ignore[typeddict-item]
    child_comment = el.find("Comment")
    if child_comment is not None:
        out["comment"] = str(child_comment.text or "")
    child_private_zone = el.find("PrivateZone")
    if child_private_zone is not None:
        out["private_zone"] = (child_private_zone.text or "").lower() == "true"
    else:
        out["private_zone"] = False
    child_hosted_zone_tier = el.find("HostedZoneTier")
    if child_hosted_zone_tier is not None:
        import capo_route_53.types.hosted_zone_tier

        out["hosted_zone_tier"] = capo_route_53.types.hosted_zone_tier._deserialize_xml(
            child_hosted_zone_tier
        )
    return out
