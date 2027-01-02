"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVerifiedAccessEndpointPortRangeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.create_verified_access_endpoint_port_range

CreateVerifiedAccessEndpointPortRangeList: TypeAlias = list[
    "capo_ec2.types.create_verified_access_endpoint_port_range.CreateVerifiedAccessEndpointPortRange"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateVerifiedAccessEndpointPortRangeList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.create_verified_access_endpoint_port_range

        capo_ec2.types.create_verified_access_endpoint_port_range._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
