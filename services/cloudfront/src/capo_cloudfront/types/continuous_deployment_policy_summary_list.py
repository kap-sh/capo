"""Generated from Smithy shape ``com.amazonaws.cloudfront#ContinuousDeploymentPolicySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.continuous_deployment_policy_summary

ContinuousDeploymentPolicySummaryList: TypeAlias = list[
    "capo_cloudfront.types.continuous_deployment_policy_summary.ContinuousDeploymentPolicySummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ContinuousDeploymentPolicySummaryList:
    import capo_cloudfront.types.continuous_deployment_policy_summary

    out: ContinuousDeploymentPolicySummaryList = []
    for child in el.findall("ContinuousDeploymentPolicySummary"):
        out.append(
            capo_cloudfront.types.continuous_deployment_policy_summary._deserialize_xml(
                child
            )
        )
    return out


def _deserialize_xml_flat(
    parent: Element, tag: str
) -> ContinuousDeploymentPolicySummaryList:
    import capo_cloudfront.types.continuous_deployment_policy_summary

    out: ContinuousDeploymentPolicySummaryList = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudfront.types.continuous_deployment_policy_summary._deserialize_xml(
                child
            )
        )
    return out
