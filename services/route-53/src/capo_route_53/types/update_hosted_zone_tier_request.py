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
def _serialize_xml(
    value: UpdateHostedZoneTierRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_route_53.types.hosted_zone_tier

    capo_route_53.types.hosted_zone_tier._serialize_xml(
        value["hosted_zone_tier"], el, "HostedZoneTier"
    )
    if "dry_run" in value:
        SubElement(el, "DryRun").text = "true" if value["dry_run"] else "false"
