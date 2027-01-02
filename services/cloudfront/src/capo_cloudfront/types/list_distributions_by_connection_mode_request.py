"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListDistributionsByConnectionModeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.connection_mode
    import capo_cloudfront.types.integer
    import capo_cloudfront.types.string


class ListDistributionsByConnectionModeRequest(TypedDict, closed=True):
    marker: NotRequired["capo_cloudfront.types.string.string"]
    """<p> The marker for the next set of distributions to retrieve.</p>"""
    max_items: NotRequired["capo_cloudfront.types.integer.integer"]
    """<p>The maximum number of distributions to return.</p>"""
    connection_mode: "capo_cloudfront.types.connection_mode.ConnectionMode"
    """<p>This field specifies whether the connection mode is through a standard distribution (direct) or a multi-tenant distribution with distribution tenants (tenant-only).</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: ListDistributionsByConnectionModeRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
