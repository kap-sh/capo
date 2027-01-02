"""Generated from Smithy shape ``com.amazonaws.cloudfront#DeleteVpcOriginResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.string
    import capo_cloudfront.types.vpc_origin


class DeleteVpcOriginResult(TypedDict, closed=True):
    vpc_origin: NotRequired["capo_cloudfront.types.vpc_origin.VpcOrigin"]
    """<p>The VPC origin.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The VPC origin ETag.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DeleteVpcOriginResult:
    out: DeleteVpcOriginResult = {}  # type: ignore[typeddict-item]
    child_vpc_origin = el.find("VpcOrigin")
    if child_vpc_origin is not None:
        import capo_cloudfront.types.vpc_origin

        out["vpc_origin"] = capo_cloudfront.types.vpc_origin._deserialize_xml(
            child_vpc_origin
        )
    return out
