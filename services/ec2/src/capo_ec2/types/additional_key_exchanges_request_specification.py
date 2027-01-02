"""Generated from Smithy shape ``com.amazonaws.ec2#AdditionalKeyExchangesRequestSpecification``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.vpn_additional_key_exchange_request

AdditionalKeyExchangesRequestSpecification: TypeAlias = list[
    "capo_ec2.types.vpn_additional_key_exchange_request.VpnAdditionalKeyExchangeRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: AdditionalKeyExchangesRequestSpecification,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.vpn_additional_key_exchange_request

        capo_ec2.types.vpn_additional_key_exchange_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
