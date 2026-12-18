"""Generated from Smithy shape ``com.amazonaws.route53#UpdateHostedZoneFeaturesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.accelerated_recovery_enabled
    import capo_route_53.types.change_guardrails
    import capo_route_53.types.dry_run
    import capo_route_53.types.public_dns_fallback_enabled
    import capo_route_53.types.resource_id


class UpdateHostedZoneFeaturesRequest(TypedDict, closed=True):
    hosted_zone_id: "capo_route_53.types.resource_id.ResourceId"
    """<p>The ID of the hosted zone for which you want to update features. This is the unique identifier for your hosted zone.</p>"""
    enable_accelerated_recovery: NotRequired[
        "capo_route_53.types.accelerated_recovery_enabled.AcceleratedRecoveryEnabled"
    ]
    """<p>Specifies whether to enable accelerated recovery for the hosted zone. Set to <code>true</code> to enable accelerated recovery, or <code>false</code> to disable it.</p>"""
    enable_public_dns_fallback: NotRequired[
        "capo_route_53.types.public_dns_fallback_enabled.PublicDNSFallbackEnabled"
    ]
    """<p>Specifies whether to enable public DNS fallback for the hosted zone. Set to <code>true</code> to enable public DNS fallback, or <code>false</code> to disable it.</p> <p>Public DNS fallback applies to the entire hosted zone and to all VPCs that are associated with it. To check whether a change has propagated, call <code>GetHostedZone</code> and review <code>PublicDNSFallbackStatus</code> in the response.</p> <p>Public DNS fallback is supported only for private hosted zones.</p>"""
    change_guardrails: NotRequired[
        "capo_route_53.types.change_guardrails.ChangeGuardrails"
    ]
    """<p>Specify the Change Guardrails to turn on or off for the hosted zone. Each entry specifies the name of a guardrail and one of the following statuses:</p> <ul> <li> <p> <code>ENABLED</code>: Turns on the guardrail.</p> </li> <li> <p> <code>DISABLED</code>: Turns off the guardrail.</p> </li> </ul> <p>Guardrails that aren't in the request keep their current status.</p> <p>You can turn on an optional guardrail only if the tier of the hosted zone offers it. You can't turn off a guardrail that the tier includes, such as <code>NS_FORMAT_CHECK</code>. In either case, Route 53 returns an <code>InvalidInput</code> error.</p>"""
    dry_run: NotRequired["capo_route_53.types.dry_run.DryRun"]
    """<p>Specifies whether to validate the request without changing any features. Route 53 returns the same errors as for a real request, but doesn't change the hosted zone. The default is <code>false</code>.</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: UpdateHostedZoneFeaturesRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    if "enable_accelerated_recovery" in value:
        SubElement(el, "EnableAcceleratedRecovery").text = (
            "true" if value["enable_accelerated_recovery"] else "false"
        )
    if "enable_public_dns_fallback" in value:
        SubElement(el, "EnablePublicDNSFallback").text = (
            "true" if value["enable_public_dns_fallback"] else "false"
        )
    if "change_guardrails" in value:
        import capo_route_53.types.change_guardrails

        capo_route_53.types.change_guardrails.serialize_xml(
            value["change_guardrails"], el, "ChangeGuardrails"
        )
    if "dry_run" in value:
        SubElement(el, "DryRun").text = "true" if value["dry_run"] else "false"


def deserialize_xml(el: Element) -> UpdateHostedZoneFeaturesRequest:
    out: UpdateHostedZoneFeaturesRequest = {}  # type: ignore[typeddict-item]
    child_hosted_zone_id = el.find("HostedZoneId")
    if child_hosted_zone_id is not None:
        out["hosted_zone_id"] = str(child_hosted_zone_id.text or "")
    else:
        out["hosted_zone_id"] = ""
    child_enable_accelerated_recovery = el.find("EnableAcceleratedRecovery")
    if child_enable_accelerated_recovery is not None:
        out["enable_accelerated_recovery"] = (
            child_enable_accelerated_recovery.text or ""
        ).lower() == "true"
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
    child_dry_run = el.find("DryRun")
    if child_dry_run is not None:
        out["dry_run"] = (child_dry_run.text or "").lower() == "true"
    return out
