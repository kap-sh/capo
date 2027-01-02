"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#TargetResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.nlb_resource
    import capo_route53_recovery_readiness.types.r53_resource_record


class TargetResource(TypedDict, closed=True):
    nlb_resource: NotRequired[
        "capo_route53_recovery_readiness.types.nlb_resource.NLBResource"
    ]
    """<p>The Network Load Balancer Resource.</p>"""
    r53_resource: NotRequired[
        "capo_route53_recovery_readiness.types.r53_resource_record.R53ResourceRecord"
    ]
    """<p>The Route 53 resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TargetResource) -> dict:
    out: dict = {}
    if "nlb_resource" in value:
        import capo_route53_recovery_readiness.types.nlb_resource

        out["nLBResource"] = (
            capo_route53_recovery_readiness.types.nlb_resource._serialize_json(
                value["nlb_resource"]
            )
        )
    if "r53_resource" in value:
        import capo_route53_recovery_readiness.types.r53_resource_record

        out["r53Resource"] = (
            capo_route53_recovery_readiness.types.r53_resource_record._serialize_json(
                value["r53_resource"]
            )
        )
    return out


def _deserialize_json(data: dict) -> TargetResource:
    out: TargetResource = {}  # type: ignore[typeddict-item]
    if data.get("nLBResource") is not None:
        import capo_route53_recovery_readiness.types.nlb_resource

        out["nlb_resource"] = (
            capo_route53_recovery_readiness.types.nlb_resource._deserialize_json(
                data["nLBResource"]
            )
        )
    if data.get("r53Resource") is not None:
        import capo_route53_recovery_readiness.types.r53_resource_record

        out["r53_resource"] = (
            capo_route53_recovery_readiness.types.r53_resource_record._deserialize_json(
                data["r53Resource"]
            )
        )
    return out
