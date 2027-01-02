"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyVerifiedAccessEndpointPortRangeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.modify_verified_access_endpoint_port_range

ModifyVerifiedAccessEndpointPortRangeList: TypeAlias = list[
    "capo_ec2.types.modify_verified_access_endpoint_port_range.ModifyVerifiedAccessEndpointPortRange"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyVerifiedAccessEndpointPortRangeList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.modify_verified_access_endpoint_port_range

        capo_ec2.types.modify_verified_access_endpoint_port_range._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
