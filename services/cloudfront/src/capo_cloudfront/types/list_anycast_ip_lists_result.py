"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListAnycastIpListsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.anycast_ip_list_collection


class ListAnycastIpListsResult(TypedDict, closed=True):
    anycast_ip_lists: NotRequired[
        "capo_cloudfront.types.anycast_ip_list_collection.AnycastIpListCollection"
    ]
    """<p>Root level tag for the <code>AnycastIpLists</code> parameters.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListAnycastIpListsResult:
    out: ListAnycastIpListsResult = {}  # type: ignore[typeddict-item]
    child_anycast_ip_lists = el.find("AnycastIpListCollection")
    if child_anycast_ip_lists is not None:
        import capo_cloudfront.types.anycast_ip_list_collection

        out["anycast_ip_lists"] = (
            capo_cloudfront.types.anycast_ip_list_collection._deserialize_xml(
                child_anycast_ip_lists
            )
        )
    return out
