"""Generated from Smithy shape ``com.amazonaws.ec2#PathFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.filter_port_range
    import capo_ec2.types.ip_address


class PathFilter(TypedDict, closed=True):
    source_address: NotRequired["capo_ec2.types.ip_address.IpAddress"]
    """<p>The source IPv4 address.</p>"""
    source_port_range: NotRequired["capo_ec2.types.filter_port_range.FilterPortRange"]
    """<p>The source port range.</p>"""
    destination_address: NotRequired["capo_ec2.types.ip_address.IpAddress"]
    """<p>The destination IPv4 address.</p>"""
    destination_port_range: NotRequired[
        "capo_ec2.types.filter_port_range.FilterPortRange"
    ]
    """<p>The destination port range.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PathFilter:
    out: PathFilter = {}  # type: ignore[typeddict-item]
    child_source_address = el.find("sourceAddress")
    if child_source_address is not None:
        out["source_address"] = str(child_source_address.text or "")
    child_source_port_range = el.find("sourcePortRange")
    if child_source_port_range is not None:
        import capo_ec2.types.filter_port_range

        out["source_port_range"] = (
            capo_ec2.types.filter_port_range._deserialize_ec2_query(
                child_source_port_range
            )
        )
    child_destination_address = el.find("destinationAddress")
    if child_destination_address is not None:
        out["destination_address"] = str(child_destination_address.text or "")
    child_destination_port_range = el.find("destinationPortRange")
    if child_destination_port_range is not None:
        import capo_ec2.types.filter_port_range

        out["destination_port_range"] = (
            capo_ec2.types.filter_port_range._deserialize_ec2_query(
                child_destination_port_range
            )
        )
    return out
