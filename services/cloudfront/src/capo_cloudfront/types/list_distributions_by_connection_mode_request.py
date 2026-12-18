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
def serialize_xml(
    value: ListDistributionsByConnectionModeRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> ListDistributionsByConnectionModeRequest:
    out: ListDistributionsByConnectionModeRequest = {}  # type: ignore[typeddict-item]
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_max_items = el.find("MaxItems")
    if child_max_items is not None:
        out["max_items"] = int(child_max_items.text or "")
    child_connection_mode = el.find("ConnectionMode")
    if child_connection_mode is not None:
        import capo_cloudfront.types.connection_mode

        out["connection_mode"] = capo_cloudfront.types.connection_mode.deserialize_xml(
            child_connection_mode
        )
    else:
        import typing

        out["connection_mode"] = typing.cast(
            "capo_cloudfront.types.connection_mode.ConnectionMode", ""
        )
    return out
