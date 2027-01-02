"""Generated from Smithy shape ``com.amazonaws.cloudfront#UpdateContinuousDeploymentPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.continuous_deployment_policy_config
    import capo_cloudfront.types.string


class UpdateContinuousDeploymentPolicyRequest(TypedDict, closed=True):
    continuous_deployment_policy_config: "capo_cloudfront.types.continuous_deployment_policy_config.ContinuousDeploymentPolicyConfig"
    """<p>The continuous deployment policy configuration.</p>"""
    id: "capo_cloudfront.types.string.string"
    """<p>The identifier of the continuous deployment policy that you are updating.</p>"""
    if_match: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The current version (<code>ETag</code> value) of the continuous deployment policy that you are updating.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: UpdateContinuousDeploymentPolicyRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.continuous_deployment_policy_config

    capo_cloudfront.types.continuous_deployment_policy_config._serialize_xml(
        value["continuous_deployment_policy_config"],
        el,
        "ContinuousDeploymentPolicyConfig",
    )
