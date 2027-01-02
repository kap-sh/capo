"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetContinuousDeploymentPolicyConfigResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.continuous_deployment_policy_config
    import capo_cloudfront.types.string


class GetContinuousDeploymentPolicyConfigResult(TypedDict, closed=True):
    continuous_deployment_policy_config: NotRequired[
        "capo_cloudfront.types.continuous_deployment_policy_config.ContinuousDeploymentPolicyConfig"
    ]
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The version identifier for the current version of the continuous deployment policy.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetContinuousDeploymentPolicyConfigResult:
    out: GetContinuousDeploymentPolicyConfigResult = {}  # type: ignore[typeddict-item]
    child_continuous_deployment_policy_config = el.find(
        "ContinuousDeploymentPolicyConfig"
    )
    if child_continuous_deployment_policy_config is not None:
        import capo_cloudfront.types.continuous_deployment_policy_config

        out["continuous_deployment_policy_config"] = (
            capo_cloudfront.types.continuous_deployment_policy_config._deserialize_xml(
                child_continuous_deployment_policy_config
            )
        )
    return out
