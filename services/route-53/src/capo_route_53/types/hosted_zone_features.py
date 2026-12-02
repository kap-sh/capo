"""Generated from Smithy shape ``com.amazonaws.route53#HostedZoneFeatures``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.accelerated_recovery_status
    import capo_route_53.types.change_guardrails
    import capo_route_53.types.change_history_feature
    import capo_route_53.types.feature_status
    import capo_route_53.types.hosted_zone_failure_reasons


class HostedZoneFeatures(TypedDict, closed=True):
    accelerated_recovery_status: NotRequired[
        "capo_route_53.types.accelerated_recovery_status.AcceleratedRecoveryStatus"
    ]
    """<p>The current status of accelerated recovery for the hosted zone.</p>"""
    public_dns_fallback_status: NotRequired[
        "capo_route_53.types.feature_status.FeatureStatus"
    ]
    """<p>The current status of public DNS fallback for the hosted zone. Valid values:</p> <ul> <li> <p> <code>ENABLED</code>: Public DNS fallback is enabled.</p> </li> <li> <p> <code>DISABLED</code>: Public DNS fallback is disabled.</p> </li> <li> <p> <code>ENABLING</code>: A request to enable public DNS fallback is still propagating.</p> </li> <li> <p> <code>DISABLING</code>: A request to disable public DNS fallback is still propagating.</p> </li> </ul>"""
    change_history: NotRequired[
        "capo_route_53.types.change_history_feature.ChangeHistoryFeature"
    ]
    """<p>The status of Change History for the hosted zone, and the earliest time from which you can read its change history.</p>"""
    failure_reasons: NotRequired[
        "capo_route_53.types.hosted_zone_failure_reasons.HostedZoneFailureReasons"
    ]
    """<p>Information about any failures that occurred when attempting to enable or configure features for the hosted zone.</p>"""
    change_guardrails: NotRequired[
        "capo_route_53.types.change_guardrails.ChangeGuardrails"
    ]
    """<p>The name and status of each Change Guardrail for the hosted zone. For the guardrail names and statuses, see <code>ChangeGuardrail</code>.</p>"""


# --- restXml ser/de ---
def serialize_xml(value: HostedZoneFeatures, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "accelerated_recovery_status" in value:
        import capo_route_53.types.accelerated_recovery_status

        capo_route_53.types.accelerated_recovery_status.serialize_xml(
            value["accelerated_recovery_status"], el, "AcceleratedRecoveryStatus"
        )
    if "public_dns_fallback_status" in value:
        import capo_route_53.types.feature_status

        capo_route_53.types.feature_status.serialize_xml(
            value["public_dns_fallback_status"], el, "PublicDNSFallbackStatus"
        )
    if "change_history" in value:
        import capo_route_53.types.change_history_feature

        capo_route_53.types.change_history_feature.serialize_xml(
            value["change_history"], el, "ChangeHistory"
        )
    if "failure_reasons" in value:
        import capo_route_53.types.hosted_zone_failure_reasons

        capo_route_53.types.hosted_zone_failure_reasons.serialize_xml(
            value["failure_reasons"], el, "FailureReasons"
        )
    if "change_guardrails" in value:
        import capo_route_53.types.change_guardrails

        capo_route_53.types.change_guardrails.serialize_xml(
            value["change_guardrails"], el, "ChangeGuardrails"
        )


def deserialize_xml(el: Element) -> HostedZoneFeatures:
    out: HostedZoneFeatures = {}  # type: ignore[typeddict-item]
    child_accelerated_recovery_status = el.find("AcceleratedRecoveryStatus")
    if child_accelerated_recovery_status is not None:
        import capo_route_53.types.accelerated_recovery_status

        out["accelerated_recovery_status"] = (
            capo_route_53.types.accelerated_recovery_status.deserialize_xml(
                child_accelerated_recovery_status
            )
        )
    child_public_dns_fallback_status = el.find("PublicDNSFallbackStatus")
    if child_public_dns_fallback_status is not None:
        import capo_route_53.types.feature_status

        out["public_dns_fallback_status"] = (
            capo_route_53.types.feature_status.deserialize_xml(
                child_public_dns_fallback_status
            )
        )
    child_change_history = el.find("ChangeHistory")
    if child_change_history is not None:
        import capo_route_53.types.change_history_feature

        out["change_history"] = (
            capo_route_53.types.change_history_feature.deserialize_xml(
                child_change_history
            )
        )
    child_failure_reasons = el.find("FailureReasons")
    if child_failure_reasons is not None:
        import capo_route_53.types.hosted_zone_failure_reasons

        out["failure_reasons"] = (
            capo_route_53.types.hosted_zone_failure_reasons.deserialize_xml(
                child_failure_reasons
            )
        )
    child_change_guardrails = el.find("ChangeGuardrails")
    if child_change_guardrails is not None:
        import capo_route_53.types.change_guardrails

        out["change_guardrails"] = (
            capo_route_53.types.change_guardrails.deserialize_xml(
                child_change_guardrails
            )
        )
    return out
