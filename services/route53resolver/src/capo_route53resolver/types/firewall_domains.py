"""Generated from Smithy shape ``com.amazonaws.route53resolver#FirewallDomains``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.firewall_domain_name

FirewallDomains: TypeAlias = list[
    "capo_route53resolver.types.firewall_domain_name.FirewallDomainName"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FirewallDomains) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> FirewallDomains:
    return [item for item in data if item is not None]
