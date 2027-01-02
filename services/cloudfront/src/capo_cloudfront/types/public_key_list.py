"""Generated from Smithy shape ``com.amazonaws.cloudfront#PublicKeyList``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.integer
    import capo_cloudfront.types.public_key_summary_list
    import capo_cloudfront.types.string


class PublicKeyList(TypedDict, closed=True):
    next_marker: NotRequired["capo_cloudfront.types.string.string"]
    """<p>If there are more elements to be listed, this element is present and contains the value that you can use for the <code>Marker</code> request parameter to continue listing your public keys where you left off.</p>"""
    max_items: "capo_cloudfront.types.integer.integer"
    """<p>The maximum number of public keys you want in the response.</p>"""
    quantity: "capo_cloudfront.types.integer.integer"
    """<p>The number of public keys in the list.</p>"""
    items: NotRequired[
        "capo_cloudfront.types.public_key_summary_list.PublicKeySummaryList"
    ]
    """<p>A list of public keys.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> PublicKeyList:
    out: PublicKeyList = {}  # type: ignore[typeddict-item]
    child_next_marker = el.find("NextMarker")
    if child_next_marker is not None:
        out["next_marker"] = str(child_next_marker.text or "")
    child_max_items = el.find("MaxItems")
    if child_max_items is not None:
        out["max_items"] = int(child_max_items.text or "")
    else:
        out["max_items"] = 0
    child_quantity = el.find("Quantity")
    if child_quantity is not None:
        out["quantity"] = int(child_quantity.text or "")
    else:
        out["quantity"] = 0
    child_items = el.find("Items")
    if child_items is not None:
        import capo_cloudfront.types.public_key_summary_list

        out["items"] = capo_cloudfront.types.public_key_summary_list._deserialize_xml(
            child_items
        )
    return out
