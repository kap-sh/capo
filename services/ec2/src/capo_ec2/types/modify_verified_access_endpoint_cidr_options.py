"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyVerifiedAccessEndpointCidrOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.modify_verified_access_endpoint_port_range_list


class ModifyVerifiedAccessEndpointCidrOptions(TypedDict, closed=True):
    port_ranges: NotRequired[
        "capo_ec2.types.modify_verified_access_endpoint_port_range_list.ModifyVerifiedAccessEndpointPortRangeList"
    ]
    """<p>The port ranges.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyVerifiedAccessEndpointCidrOptions,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "port_ranges" in value:
        import capo_ec2.types.modify_verified_access_endpoint_port_range_list

        capo_ec2.types.modify_verified_access_endpoint_port_range_list._serialize_ec2_query(
            value["port_ranges"], pairs, f"{key_prefix}PortRange"
        )
