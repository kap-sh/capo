"""Generated from Smithy shape ``com.amazonaws.ecs#ServiceRevisionLoadBalancer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.string


class ServiceRevisionLoadBalancer(TypedDict, closed=True):
    target_group_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the target group associated with the service revision.</p>"""
    production_listener_rule: NotRequired["capo_ecs.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the production listener rule or listener that directs traffic to the target group associated with the service revision.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ServiceRevisionLoadBalancer:
    out: ServiceRevisionLoadBalancer = {}  # type: ignore[typeddict-item]
    if data.get("targetGroupArn") is not None:
        out["target_group_arn"] = data["targetGroupArn"]
    if data.get("productionListenerRule") is not None:
        out["production_listener_rule"] = data["productionListenerRule"]
    return out
