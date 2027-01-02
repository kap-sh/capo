"""Generated from Smithy shape ``com.amazonaws.ec2#DisableAwsNetworkPerformanceMetricSubscriptionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean


class DisableAwsNetworkPerformanceMetricSubscriptionResult(TypedDict, closed=True):
    output: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the unsubscribe action was successful.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> DisableAwsNetworkPerformanceMetricSubscriptionResult:
    out: DisableAwsNetworkPerformanceMetricSubscriptionResult = {}  # type: ignore[typeddict-item]
    child_output = el.find("output")
    if child_output is not None:
        out["output"] = (child_output.text or "").lower() == "true"
    return out
