"""Generated from Smithy shape ``com.amazonaws.ec2#ClientVpnEndpointIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.client_vpn_endpoint_id

ClientVpnEndpointIdList: TypeAlias = list[
    "capo_ec2.types.client_vpn_endpoint_id.ClientVpnEndpointId"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ClientVpnEndpointIdList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
