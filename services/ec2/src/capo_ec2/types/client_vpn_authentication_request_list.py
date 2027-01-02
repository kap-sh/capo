"""Generated from Smithy shape ``com.amazonaws.ec2#ClientVpnAuthenticationRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.client_vpn_authentication_request

ClientVpnAuthenticationRequestList: TypeAlias = list[
    "capo_ec2.types.client_vpn_authentication_request.ClientVpnAuthenticationRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ClientVpnAuthenticationRequestList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.client_vpn_authentication_request

        capo_ec2.types.client_vpn_authentication_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
