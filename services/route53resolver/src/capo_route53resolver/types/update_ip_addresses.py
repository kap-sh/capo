"""Generated from Smithy shape ``com.amazonaws.route53resolver#UpdateIpAddresses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.update_ip_address

UpdateIpAddresses: TypeAlias = list[
    "capo_route53resolver.types.update_ip_address.UpdateIpAddress"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateIpAddresses) -> list:
    import capo_route53resolver.types.update_ip_address

    out: list = []
    for item in value:
        out.append(
            capo_route53resolver.types.update_ip_address._serialize_aws_json_1_1(item)
        )
    return out
