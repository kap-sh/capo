"""Generated from Smithy shape ``com.amazonaws.route53#UpdateHostedZoneTierRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.dry_run
    import capo_route_53.types.hosted_zone_tier
    import capo_route_53.types.resource_id


class UpdateHostedZoneTierRequest(TypedDict, closed=True):
    hosted_zone_id: "capo_route_53.types.resource_id.ResourceId"
    """<p>Specify the ID of the hosted zone whose tier you want to change.</p>"""
    hosted_zone_tier: "capo_route_53.types.hosted_zone_tier.HostedZoneTier"
    """<p>Specify the tier to move the hosted zone to. Valid values are the following:</p> <ul> <li> <p> <code>STANDARD</code>: The default tier for new hosted zones.</p> </li> <li> <p> <code>ADVANCED</code>: A tier that includes Change History and offers more optional features.</p> </li> </ul>"""
    dry_run: NotRequired["capo_route_53.types.dry_run.DryRun"]
    """<p>Specifies whether to validate the request without changing the tier. Route 53 returns the same errors as for a real request, but doesn't change the hosted zone. The default is <code>false</code>.</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: UpdateHostedZoneTierRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_route_53.types.hosted_zone_tier

    capo_route_53.types.hosted_zone_tier.serialize_xml(
        value["hosted_zone_tier"], el, "HostedZoneTier"
    )
    if "dry_run" in value:
        SubElement(el, "DryRun").text = "true" if value["dry_run"] else "false"


def deserialize_xml(el: Element) -> UpdateHostedZoneTierRequest:
    out: UpdateHostedZoneTierRequest = {}  # type: ignore[typeddict-item]
    child_hosted_zone_id = el.find("HostedZoneId")
    if child_hosted_zone_id is not None:
        out["hosted_zone_id"] = str(child_hosted_zone_id.text or "")
    else:
        out["hosted_zone_id"] = ""
    child_hosted_zone_tier = el.find("HostedZoneTier")
    if child_hosted_zone_tier is not None:
        import capo_route_53.types.hosted_zone_tier

        out["hosted_zone_tier"] = capo_route_53.types.hosted_zone_tier.deserialize_xml(
            child_hosted_zone_tier
        )
    else:
        import typing

        out["hosted_zone_tier"] = typing.cast(
            "capo_route_53.types.hosted_zone_tier.HostedZoneTier", ""
        )
    child_dry_run = el.find("DryRun")
    if child_dry_run is not None:
        out["dry_run"] = (child_dry_run.text or "").lower() == "true"
    return out
