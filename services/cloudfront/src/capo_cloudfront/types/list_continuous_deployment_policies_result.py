"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListContinuousDeploymentPoliciesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.continuous_deployment_policy_list


class ListContinuousDeploymentPoliciesResult(TypedDict, closed=True):
    continuous_deployment_policy_list: NotRequired[
        "capo_cloudfront.types.continuous_deployment_policy_list.ContinuousDeploymentPolicyList"
    ]
    """<p>A list of continuous deployment policies.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListContinuousDeploymentPoliciesResult:
    out: ListContinuousDeploymentPoliciesResult = {}  # type: ignore[typeddict-item]
    child_continuous_deployment_policy_list = el.find("ContinuousDeploymentPolicyList")
    if child_continuous_deployment_policy_list is not None:
        import capo_cloudfront.types.continuous_deployment_policy_list

        out["continuous_deployment_policy_list"] = (
            capo_cloudfront.types.continuous_deployment_policy_list._deserialize_xml(
                child_continuous_deployment_policy_list
            )
        )
    return out
