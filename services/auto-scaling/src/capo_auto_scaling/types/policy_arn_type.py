"""Generated from Smithy shape ``com.amazonaws.autoscaling#PolicyARNType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.alarms
    import capo_auto_scaling.types.resource_name


class PolicyARNType(TypedDict, closed=True):
    policy_arn: NotRequired["capo_auto_scaling.types.resource_name.ResourceName"]
    """<p>The Amazon Resource Name (ARN) of the policy.</p>"""
    alarms: NotRequired["capo_auto_scaling.types.alarms.Alarms"]
    """<p>The CloudWatch alarms created for the target tracking scaling policy.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PolicyARNType:
    out: PolicyARNType = {}  # type: ignore[typeddict-item]
    child_policy_arn = el.find("PolicyARN")
    if child_policy_arn is not None:
        out["policy_arn"] = str(child_policy_arn.text or "")
    child_alarms = el.find("Alarms")
    if child_alarms is not None:
        import capo_auto_scaling.types.alarms

        out["alarms"] = capo_auto_scaling.types.alarms._deserialize_query(child_alarms)
    return out
