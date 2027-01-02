"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateContinuousDeploymentPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.continuous_deployment_policy_config


class CreateContinuousDeploymentPolicyRequest(TypedDict, closed=True):
    continuous_deployment_policy_config: "capo_cloudfront.types.continuous_deployment_policy_config.ContinuousDeploymentPolicyConfig"
    """<p>Contains the configuration for a continuous deployment policy.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: CreateContinuousDeploymentPolicyRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.continuous_deployment_policy_config

    capo_cloudfront.types.continuous_deployment_policy_config._serialize_xml(
        value["continuous_deployment_policy_config"],
        el,
        "ContinuousDeploymentPolicyConfig",
    )
