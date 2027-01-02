"""Generated from Smithy shape ``com.amazonaws.ec2#PathRequestFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.ip_address
    import capo_ec2.types.request_filter_port_range


class PathRequestFilter(TypedDict, closed=True):
    source_address: NotRequired["capo_ec2.types.ip_address.IpAddress"]
    """<p>The source IPv4 address.</p>"""
    source_port_range: NotRequired[
        "capo_ec2.types.request_filter_port_range.RequestFilterPortRange"
    ]
    """<p>The source port range.</p>"""
    destination_address: NotRequired["capo_ec2.types.ip_address.IpAddress"]
    """<p>The destination IPv4 address.</p>"""
    destination_port_range: NotRequired[
        "capo_ec2.types.request_filter_port_range.RequestFilterPortRange"
    ]
    """<p>The destination port range.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: PathRequestFilter, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "source_address" in value:
        pairs.append((f"{key_prefix}SourceAddress", str(value["source_address"])))
    if "source_port_range" in value:
        import capo_ec2.types.request_filter_port_range

        capo_ec2.types.request_filter_port_range._serialize_ec2_query(
            value["source_port_range"], pairs, f"{key_prefix}SourcePortRange"
        )
    if "destination_address" in value:
        pairs.append(
            (f"{key_prefix}DestinationAddress", str(value["destination_address"]))
        )
    if "destination_port_range" in value:
        import capo_ec2.types.request_filter_port_range

        capo_ec2.types.request_filter_port_range._serialize_ec2_query(
            value["destination_port_range"], pairs, f"{key_prefix}DestinationPortRange"
        )
