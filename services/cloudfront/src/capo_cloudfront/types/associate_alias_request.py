"""Generated from Smithy shape ``com.amazonaws.cloudfront#AssociateAliasRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class AssociateAliasRequest(TypedDict, closed=True):
    target_distribution_id: "capo_cloudfront.types.string.string"
    """<p>The ID of the standard distribution that you're associating the alias with.</p>"""
    alias: "capo_cloudfront.types.string.string"
    """<p>The alias (also known as a CNAME) to add to the target standard distribution.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: AssociateAliasRequest, parent: Element, tag: str) -> None:
    SubElement(parent, tag)
