"""Generated from Smithy shape ``com.amazonaws.ec2#ClientVpnTrustProviderRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.client_vpn_trust_provider_request

ClientVpnTrustProviderRequestList: TypeAlias = list[
    "capo_ec2.types.client_vpn_trust_provider_request.ClientVpnTrustProviderRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ClientVpnTrustProviderRequestList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.client_vpn_trust_provider_request

        capo_ec2.types.client_vpn_trust_provider_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
