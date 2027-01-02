"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#FirewallDomainLists``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53globalresolver.types.firewall_domain_lists_item

FirewallDomainLists: TypeAlias = list[
    "capo_route53globalresolver.types.firewall_domain_lists_item.FirewallDomainListsItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FirewallDomainLists:
    import capo_route53globalresolver.types.firewall_domain_lists_item

    out: FirewallDomainLists = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53globalresolver.types.firewall_domain_lists_item._deserialize_json(
                item
            )
        )
    return out
