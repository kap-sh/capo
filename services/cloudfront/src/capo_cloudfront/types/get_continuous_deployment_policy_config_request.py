"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetContinuousDeploymentPolicyConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class GetContinuousDeploymentPolicyConfigRequest(TypedDict, closed=True):
    id: "capo_cloudfront.types.string.string"
    """<p>The identifier of the continuous deployment policy whose configuration you are getting.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: GetContinuousDeploymentPolicyConfigRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
