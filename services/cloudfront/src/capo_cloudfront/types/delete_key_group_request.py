"""Generated from Smithy shape ``com.amazonaws.cloudfront#DeleteKeyGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class DeleteKeyGroupRequest(TypedDict, closed=True):
    id: "capo_cloudfront.types.string.string"
    """<p>The identifier of the key group that you are deleting. To get the identifier, use <code>ListKeyGroups</code>.</p>"""
    if_match: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The version of the key group that you are deleting. The version is the key group's <code>ETag</code> value. To get the <code>ETag</code>, use <code>GetKeyGroup</code> or <code>GetKeyGroupConfig</code>.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: DeleteKeyGroupRequest, parent: Element, tag: str) -> None:
    SubElement(parent, tag)
