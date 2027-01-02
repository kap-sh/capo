"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateContinuousDeploymentPolicyResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.continuous_deployment_policy
    import capo_cloudfront.types.string


class CreateContinuousDeploymentPolicyResult(TypedDict, closed=True):
    continuous_deployment_policy: NotRequired[
        "capo_cloudfront.types.continuous_deployment_policy.ContinuousDeploymentPolicy"
    ]
    """<p>A continuous deployment policy.</p>"""
    location: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The location of the continuous deployment policy.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The version identifier for the current version of the continuous deployment policy.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CreateContinuousDeploymentPolicyResult:
    out: CreateContinuousDeploymentPolicyResult = {}  # type: ignore[typeddict-item]
    child_continuous_deployment_policy = el.find("ContinuousDeploymentPolicy")
    if child_continuous_deployment_policy is not None:
        import capo_cloudfront.types.continuous_deployment_policy

        out["continuous_deployment_policy"] = (
            capo_cloudfront.types.continuous_deployment_policy._deserialize_xml(
                child_continuous_deployment_policy
            )
        )
    return out
