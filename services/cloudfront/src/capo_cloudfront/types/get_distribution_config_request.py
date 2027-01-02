"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetDistributionConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class GetDistributionConfigRequest(TypedDict, closed=True):
    id: "capo_cloudfront.types.string.string"
    """<p>The distribution's ID. If the ID is empty, an empty distribution configuration is returned.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: GetDistributionConfigRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
