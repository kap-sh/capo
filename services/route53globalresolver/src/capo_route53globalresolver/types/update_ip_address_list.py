"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#UpdateIpAddressList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53globalresolver.types.update_ip_address_entry

UpdateIpAddressList: TypeAlias = list[
    "capo_route53globalresolver.types.update_ip_address_entry.UpdateIpAddressEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateIpAddressList) -> list:
    import capo_route53globalresolver.types.update_ip_address_entry

    out: list = []
    for item in value:
        out.append(
            capo_route53globalresolver.types.update_ip_address_entry._serialize_json(
                item
            )
        )
    return out
