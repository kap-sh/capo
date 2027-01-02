"""Generated from Smithy shape ``com.amazonaws.route53resolver#FirewallDomainListMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.firewall_domain_list_metadata

FirewallDomainListMetadataList: TypeAlias = list[
    "capo_route53resolver.types.firewall_domain_list_metadata.FirewallDomainListMetadata"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FirewallDomainListMetadataList:
    import capo_route53resolver.types.firewall_domain_list_metadata

    out: FirewallDomainListMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53resolver.types.firewall_domain_list_metadata._deserialize_aws_json_1_1(
                item
            )
        )
    return out
