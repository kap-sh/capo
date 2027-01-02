"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#ResourceResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__string
    import capo_route53_recovery_readiness.types.readiness
    import capo_route53_recovery_readiness.types.readiness_check_timestamp


class ResourceResult(TypedDict, closed=True):
    component_id: NotRequired["capo_route53_recovery_readiness.types.__string.__string"]
    """<p>The component id of the resource.</p>"""
    last_checked_timestamp: NotRequired[
        "capo_route53_recovery_readiness.types.readiness_check_timestamp.ReadinessCheckTimestamp"
    ]
    """<p>The time (UTC) that the resource was last checked for readiness, in ISO-8601 format.</p>"""
    readiness: NotRequired["capo_route53_recovery_readiness.types.readiness.Readiness"]
    """<p>The readiness of a resource.</p>"""
    resource_arn: NotRequired["capo_route53_recovery_readiness.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceResult:
    out: ResourceResult = {}  # type: ignore[typeddict-item]
    if data.get("componentId") is not None:
        out["component_id"] = data["componentId"]
    if data.get("lastCheckedTimestamp") is not None:
        import capo_route53_recovery_readiness.types.readiness_check_timestamp

        out["last_checked_timestamp"] = (
            capo_route53_recovery_readiness.types.readiness_check_timestamp._deserialize_json(
                data["lastCheckedTimestamp"]
            )
        )
    if data.get("readiness") is not None:
        import capo_route53_recovery_readiness.types.readiness

        out["readiness"] = (
            capo_route53_recovery_readiness.types.readiness._deserialize_json(
                data["readiness"]
            )
        )
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    return out
