"""Generated from Smithy shape ``com.amazonaws.cloudfront#DeleteVpcOriginRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class DeleteVpcOriginRequest(TypedDict, closed=True):
    id: "capo_cloudfront.types.string.string"
    """<p>The VPC origin ID.</p>"""
    if_match: "capo_cloudfront.types.string.string"
    """<p>The version identifier of the VPC origin to delete. This is the <code>ETag</code> value returned in the response to <a>GetVpcOrigin</a>.</p>"""


# --- restXml ser/de ---
def serialize_xml(value: DeleteVpcOriginRequest, parent: Element, tag: str) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> DeleteVpcOriginRequest:
    out: DeleteVpcOriginRequest = {}  # type: ignore[typeddict-item]
    child_id = el.find("Id")
    if child_id is not None:
        out["id"] = str(child_id.text or "")
    else:
        out["id"] = ""
    return out
