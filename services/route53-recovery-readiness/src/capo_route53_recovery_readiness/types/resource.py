"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#Resource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__list_of__string
    import capo_route53_recovery_readiness.types.__string
    import capo_route53_recovery_readiness.types.dns_target_resource


class Resource(TypedDict, closed=True):
    component_id: NotRequired["capo_route53_recovery_readiness.types.__string.__string"]
    """<p>The component identifier of the resource, generated when DNS target resource is used.</p>"""
    dns_target_resource: NotRequired[
        "capo_route53_recovery_readiness.types.dns_target_resource.DNSTargetResource"
    ]
    """<p>The DNS target resource.</p>"""
    readiness_scopes: NotRequired[
        "capo_route53_recovery_readiness.types.__list_of__string.__listOf__string"
    ]
    """<p>A list of recovery group Amazon Resource Names (ARNs) and cell ARNs that this resource is contained within.</p>"""
    resource_arn: NotRequired["capo_route53_recovery_readiness.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Resource) -> dict:
    out: dict = {}
    if "component_id" in value:
        out["componentId"] = value["component_id"]
    if "dns_target_resource" in value:
        import capo_route53_recovery_readiness.types.dns_target_resource

        out["dnsTargetResource"] = (
            capo_route53_recovery_readiness.types.dns_target_resource._serialize_json(
                value["dns_target_resource"]
            )
        )
    if "readiness_scopes" in value:
        import capo_route53_recovery_readiness.types.__list_of__string

        out["readinessScopes"] = (
            capo_route53_recovery_readiness.types.__list_of__string._serialize_json(
                value["readiness_scopes"]
            )
        )
    if "resource_arn" in value:
        out["resourceArn"] = value["resource_arn"]
    return out


def _deserialize_json(data: dict) -> Resource:
    out: Resource = {}  # type: ignore[typeddict-item]
    if data.get("componentId") is not None:
        out["component_id"] = data["componentId"]
    if data.get("dnsTargetResource") is not None:
        import capo_route53_recovery_readiness.types.dns_target_resource

        out["dns_target_resource"] = (
            capo_route53_recovery_readiness.types.dns_target_resource._deserialize_json(
                data["dnsTargetResource"]
            )
        )
    if data.get("readinessScopes") is not None:
        import capo_route53_recovery_readiness.types.__list_of__string

        out["readiness_scopes"] = (
            capo_route53_recovery_readiness.types.__list_of__string._deserialize_json(
                data["readinessScopes"]
            )
        )
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    return out
