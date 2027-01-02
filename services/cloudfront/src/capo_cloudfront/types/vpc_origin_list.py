"""Generated from Smithy shape ``com.amazonaws.cloudfront#VpcOriginList``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.boolean
    import capo_cloudfront.types.integer
    import capo_cloudfront.types.string
    import capo_cloudfront.types.vpc_origin_summary_list


class VpcOriginList(TypedDict, closed=True):
    marker: "capo_cloudfront.types.string.string"
    """<p>The marker associated with the VPC origins list.</p>"""
    next_marker: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The next marker associated with the VPC origins list.</p>"""
    max_items: "capo_cloudfront.types.integer.integer"
    """<p>The maximum number of items included in the list.</p>"""
    is_truncated: "capo_cloudfront.types.boolean.boolean"
    """<p>A flag that indicates whether more VPC origins remain to be listed. If your results were truncated, you can make a follow-up pagination request using the <code>Marker</code> request parameter to retrieve more VPC origins in the list.</p>"""
    quantity: "capo_cloudfront.types.integer.integer"
    """<p>The number of VPC origins in the list.</p>"""
    items: NotRequired[
        "capo_cloudfront.types.vpc_origin_summary_list.VpcOriginSummaryList"
    ]
    """<p>The items of the VPC origins list.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> VpcOriginList:
    out: VpcOriginList = {}  # type: ignore[typeddict-item]
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    else:
        out["marker"] = ""
    child_next_marker = el.find("NextMarker")
    if child_next_marker is not None:
        out["next_marker"] = str(child_next_marker.text or "")
    child_max_items = el.find("MaxItems")
    if child_max_items is not None:
        out["max_items"] = int(child_max_items.text or "")
    else:
        out["max_items"] = 0
    child_is_truncated = el.find("IsTruncated")
    if child_is_truncated is not None:
        out["is_truncated"] = (child_is_truncated.text or "").lower() == "true"
    else:
        out["is_truncated"] = False
    child_quantity = el.find("Quantity")
    if child_quantity is not None:
        out["quantity"] = int(child_quantity.text or "")
    else:
        out["quantity"] = 0
    child_items = el.find("Items")
    if child_items is not None:
        import capo_cloudfront.types.vpc_origin_summary_list

        out["items"] = capo_cloudfront.types.vpc_origin_summary_list._deserialize_xml(
            child_items
        )
    return out
